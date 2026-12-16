"""Kontrolliertes Weitertraining ab dem gespeicherten PPO-Modell, nur mit synthetischen Daten."""
import argparse
import csv
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback
from stable_baselines3.common.vec_env import DummyVecEnv

from inventory import Config
from train import TrainingStream, HORIZON, N_ENVS, ROLLOUT
from review import scenarios, run, totals

ROOT = Path(__file__).resolve().parent
BASE = ROOT / "models/receipt_ppo_B_250_742.zip"
START, END, INTERVAL = 468_000, 1_040_000, 52_000
PENALTIES = (0, 180, 600)
ALPHA = 0.00035
TRAIN_START = 10_000
VAL = range(7_000_000, 7_000_250)
TEST = range(8_000_000, 8_001_000)
OUTPUT = ROOT / "fortsetzung"
LIMIT = 1.05
SERVICE = 90.0


def metrics(model, paths):
    # Messung IMMER mit regulären Preisen. Die Zusatzstrafe gilt nur beim Lernen.
    weeks = run("PPO", model, "eingang", paths, VAL)
    years = totals(weeks)
    return dict(chf=years.total_chf.mean(), otif=years.otif_pct.mean(),
                scrap=years.scrap_units.mean()*1000, backlog=years.backlog_weeks.mean())


class Progress(BaseCallback):
    def __init__(self, path, penalty, writer):
        super().__init__()
        self.path, self.penalty, self.writer = path, penalty, writer
        self.paths = scenarios("eingang", VAL)
        self.scores = []
        self.scrap = np.zeros(N_ENVS)
        self.episode = 0

    def _on_step(self):
        for i, (done, info) in enumerate(zip(self.locals["dones"], self.locals["infos"])):
            self.scrap[i] += info["scrap"]
            if done:
                self.writer.writerow([self.num_timesteps, TRAIN_START+self.episode,
                                      info["cumulative_chf"] - self.penalty*self.scrap[i],
                                      self.scrap[i]*1000, -info["cumulative_chf"]/10000])
                self.scrap[i] = 0.
                self.episode += 1
        return True

    def assess(self):
        step = self.num_timesteps
        current = dict(penalty=self.penalty, steps=step, **metrics(self.model, self.paths))
        self.scores.append(current)
        pd.DataFrame(self.scores).to_csv(self.path / "valid.csv", index=False)
        self.model.save(self.path / f"ppo_{step}.zip")
        print(self.penalty, step, "Validierung", round(current['chf']), round(current['otif'], 2),
              round(current['scrap']), flush=True)

    def _on_rollout_start(self):
        if self.num_timesteps % INTERVAL == 0:
            self.assess()

    def _on_training_end(self):
        self.assess()
        assert self.episode == (END-START)//HORIZON
        assert [s["steps"] for s in self.scores] == list(range(START, END+1, INTERVAL))


def train_more(dest, penalty, base=BASE):
    assert (END-START) % (N_ENVS * ROLLOUT) == 0
    path = dest / f"lauf_{penalty}"
    path.mkdir(parents=True, exist_ok=False)
    cfg = Config(on_receipt=True, scrap=60. + penalty)
    env = DummyVecEnv([lambda i=i: TrainingStream(TRAIN_START+i, cfg) for i in range(N_ENVS)])
    model = PPO.load(base, device="cpu", env=env, learning_rate=ALPHA, seed=8742)
    assert model.num_timesteps == START
    with (path / "train.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["steps", "seed", "chf", "scrap_pcs", "reward_train"])
        model.learn(total_timesteps=END-START, reset_num_timesteps=False,
                    callback=Progress(path, penalty, writer))
    env.close()


def choose(scores):
    """Zwei getrennte Fragestellungen. Kein Zugriff auf Testwerte."""
    ref = scores.query("steps == @START and penalty == 0").iloc[0]
    more = scores[scores.steps > START]
    cost = more[more.penalty == 0].sort_values(["chf", "steps"]).iloc[0]
    candidates = more[(more.penalty > 0) & (more.otif >= SERVICE) &
                      (more.chf <= LIMIT * ref.chf)]
    if candidates.empty:
        raise ValueError("Kein Materialmodell erfüllt die vorab gesetzten Grenzen.")
    waste = candidates.sort_values(["scrap", "chf", "steps", "penalty"]).iloc[0]
    return {k: {"penalty": int(v.penalty), "steps": int(v.steps)}
            for k,v in [("Kosten",cost), ("Material",waste)]}


if __name__ == "__main__":
    torch.set_num_threads(1)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ordner", type=Path)
    parser.add_argument("--strafe", type=int, choices=PENALTIES)
    args = parser.parse_args()
    for penalty in PENALTIES if args.strafe is None else (args.strafe,):
        train_more(args.ordner, penalty)
