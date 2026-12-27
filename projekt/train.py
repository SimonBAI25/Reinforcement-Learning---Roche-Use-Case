"""Zwei PPO-Läufe, Validierung ohne Testdaten. Aufruf siehe README.md."""
from pathlib import Path
import argparse
import csv
import numpy as np
import gymnasium as gym
import torch
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback
from stable_baselines3.common.vec_env import DummyVecEnv
from inventory import Config, RocheInventoryEnv

N_ENVS, HORIZON, ROLLOUT = 20, 52, 104
TRAIN_YEARS = 10_000
VALID = range(1_000_000, 1_000_040)
TEST = range(2_000_000, 2_000_100)
RATES = {"A": 0.0003, "B": 0.001}
MODEL_DIR, RESULTS = Path("models"), Path("results")


class TrainingStream(gym.Wrapper):
    """Gleiche synthetische Trainingsjahre und Reihenfolge für beide Lernraten."""
    def __init__(self, worker, cfg):
        super().__init__(RocheInventoryEnv(cfg))
        self.next_seed = worker

    def reset(self, **kwargs):
        seed = self.next_seed
        self.next_seed += N_ENVS
        return self.env.reset(seed=seed)

    def step(self, action):
        obs, r, term, trunc, info = self.env.step(action)
        # Nur für das numerische Training. Das Gym-Environment liefert -CHF/1000.
        return obs, r * .1, term, trunc, info


def validation(model, cfg):
    envs = [RocheInventoryEnv(cfg) for _ in VALID]
    obs = np.stack([e.reset(seed=s)[0] for e,s in zip(envs, VALID)])
    for _ in range(cfg.horizon):
        acts, _ = model.predict(obs, deterministic=True)
        obs = np.stack([e.step(a)[0] for e,a in zip(envs,acts)])
    return float(np.mean([e.cost for e in envs])), float(np.mean([e.stops for e in envs]))


class Track(BaseCallback):
    def __init__(self, name, cfg, curves, checks, model_dir=MODEL_DIR):
        self.model_dir = model_dir
        super().__init__()
        self.name, self.cfg, self.curves, self.checks = name, cfg, curves, checks
        self.best = float("inf")
        self.completed = 0

    def _on_step(self):
        for done, info in zip(self.locals["dones"], self.locals["infos"]):
            if done:
                # Historische Spalte episode_reward ist der Umgebungs-Return.
                # Der Trainings-Wrapper skaliert jede dieser Belohnungen mit 0.1.
                self.curves.writerow([self.num_timesteps, self.completed, -info["cumulative_chf"]/1000])
                self.completed += 1
        return True

    def assess(self):
        cost, stops = validation(self.model, self.cfg)
        self.checks.writerow([self.num_timesteps, cost, stops])
        print(self.name, self.num_timesteps, "val CHF", round(cost), "stops", stops, flush=True)
        if cost < self.best:
            self.best = cost
            self.model.save(self.model_dir / self.name)

    def _on_rollout_start(self):
        if self.num_timesteps and self.num_timesteps % (HORIZON * 500) == 0:
            self.assess()

    def _on_training_end(self):
        self.assess()


def train(run, stockout=250., seed=742, receipt=False, *, output=Path("."), tracker=Track):
    torch.set_num_threads(1)
    models, results = Path(output) / MODEL_DIR, Path(output) / RESULTS
    models.mkdir(parents=True, exist_ok=True)
    results.mkdir(parents=True, exist_ok=True)
    cfg = Config(stockout=stockout,on_receipt=receipt)
    name = ("receipt_" if receipt else "") + f"ppo_{run}_{stockout:g}_{seed}"
    vector = DummyVecEnv([lambda i=i: TrainingStream(i,cfg) for i in range(N_ENVS)])
    model = PPO("MlpPolicy", vector, n_steps=ROLLOUT, batch_size=416, n_epochs=5,
                policy_kwargs=dict(net_arch=dict(pi=[64,64], vf=[64,64])),
                learning_rate=RATES[run], gamma=.99, gae_lambda=.95,
                ent_coef=.005, clip_range=.2, seed=seed, device="cpu", verbose=0)
    with (results/f"{name}_train.csv").open("w", newline="") as a, \
            (results/f"{name}_valid.csv").open("w", newline="") as b:
        curves, checks = csv.writer(a), csv.writer(b)
        curves.writerow(["steps", "scenario_seed", "episode_reward"])
        checks.writerow(["steps", "mean_chf", "mean_backlog_weeks"])
        model.learn(total_timesteps=TRAIN_YEARS*HORIZON, callback=tracker(name, cfg, curves, checks, models))
    vector.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", choices=["A","B","both"], default="both")
    parser.add_argument("--stockout", type=float, default=250.)
    parser.add_argument("--seed", type=int, default=742)
    parser.add_argument("--receipt", action="store_true", help="Kapazität bei Wareneingang")
    args = parser.parse_args()
    for r in RATES if args.run == "both" else [args.run]:
        train(r, args.stockout, args.seed, args.receipt)
