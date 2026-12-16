"""PPO variiert die Reserve einer Prognoseregel. Training ausschliesslich im Simulator."""
import argparse
import csv
from pathlib import Path
from math import ceil
from statistics import NormalDist
import gymnasium as gym
import numpy as np
import torch
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback
from stable_baselines3.common.vec_env import DummyVecEnv
from inventory import Config, RocheInventoryEnv, squash
from baselines import lead_time_moments

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ziel95"
SEEDS = (742,194,2026)
N, HORIZON, ROLL = 20, 52, 104
STEPS, INTERVAL = 416_000, 52_000
TRAIN = 30_000
CAL = range(9_000_000, 9_000_500)
TEST = range(10_000_000, 10_001_000)
TARGET, INTERNAL = 95., 96.
GRID = [(p,g) for p in (.975,.98,.985,.99,.995,.999) for g in (20,30,40,50)]
OFFSETS = (-15,-10,-5,0,5,10,15)
P, GAP = .985,40
Z = NormalDist().inv_cdf(P)


def threshold(e):
    mu, sd = lead_time_moments(e)
    return mu + Z*sd + e.expected_scrap


def volume(pos, point, adjustment):
    point += adjustment
    if pos > point:
        return 0
    return min(6, ceil((point+GAP-pos)/10))


def encode(e, obs):
    """Information zum Zeitpunkt der Bestellung. Alle Mengen in Tausend Stück."""
    t = threshold(e)
    five = e.position - e.expected_scrap - sum(e.forecast)
    extra = [squash(t-e.position,10), squash(five-20,15), squash(e.forecast[4]-20,10)]
    return np.concatenate([obs, np.asarray(extra, dtype=np.float32)]), t


def score(cost, holding, scrap_thousands):
    # Studiengewichtung, keine Änderung der kaufmännischen Testkosten.
    return cost + .5*holding + 100*scrap_thousands


class Reserve(gym.Wrapper):
    def __init__(self, i):
        super().__init__(RocheInventoryEnv(Config(on_receipt=True)))
        self.next_seed = TRAIN+i
        self.observation_space = gym.spaces.Box(-1., 1., (18,), dtype=np.float32)
        self.action_space = gym.spaces.Discrete(len(OFFSETS))
        self.penalty = 4000.

    def reset(self, **kwargs):
        self.year = self.next_seed
        self.next_seed += N
        obs, info = self.env.reset(seed=self.year)
        self.failed = self.n = self.holding = self.scrap = self.total_loss = 0.
        x, self.point = encode(self.env,obs)
        return x, info

    def step(self, action):
        order = volume(self.env.position, self.point, OFFSETS[int(action)])
        obs, _, done, trunc, info = self.env.step(order)
        missed = int(info['otif']==0)
        count = int(info['otif'] is not None)
        self.failed += missed
        self.n += count
        self.holding += info['holding_chf']
        self.scrap += info['scrap']
        loss = score(info['total_chf'],info['holding_chf'],info['scrap']) + self.penalty*missed
        self.total_loss += loss
        if trunc:
            info['log95'] = (self.year,info['cumulative_chf'],self.holding,self.scrap,
                             self.n,self.failed,self.penalty,-self.total_loss/10000)
        x, self.point = encode(self.env, obs)
        return x, -loss/10000, done, trunc, info


class Track(BaseCallback):
    def __init__(self,path,writer):
        super().__init__()
        self.path, self.writer = path,writer

    def _on_training_start(self):
        self.model.save(self.path/'stand_0.zip')

    def _on_rollout_start(self):
        if self.num_timesteps and self.num_timesteps % INTERVAL == 0:
            self.model.save(self.path/f'stand_{self.num_timesteps}.zip')
        self.annual = []

    def _on_step(self):
        for info in self.locals['infos']:
            if 'log95' in info:
                row = info['log95']
                self.writer.writerow([self.num_timesteps,*row])
                self.annual.append(100*(1-row[5]/row[4]))
        return True

    def _on_rollout_end(self):
        assert len(self.annual)==N*ROLL//HORIZON
        # Nur abgeschlossene Trainingsjahre. Richtung der Anpassung ist vorgegeben.
        old = self.training_env.get_attr('penalty')[0]
        service = np.mean(self.annual)
        new = float(np.clip(old+160*(INTERNAL-service),0.,12000.))
        self.training_env.set_attr('penalty',new)
        if self.num_timesteps % INTERVAL == 0:
            print(self.path.name,self.num_timesteps,'Training, letzte 40 Jahre',
                  round(service,2),'Gewicht',round(old),flush=True)

    def _on_training_end(self):
        self.model.save(self.path/f'stand_{self.num_timesteps}.zip')


def train(path,seed,steps=STEPS):
    torch.set_num_threads(1)
    path = path/f'ppo_{seed}'
    path.mkdir(parents=True,exist_ok=False)
    env = DummyVecEnv([lambda i=i:Reserve(i) for i in range(N)])
    model = PPO("MlpPolicy",env, n_steps=ROLL,batch_size=416,n_epochs=5,learning_rate=.0007,
                gamma=.99,gae_lambda=.95,ent_coef=.005,clip_range=.2,seed=seed,device="cpu",
                policy_kwargs=dict(net_arch=dict(pi=[64,64],vf=[64,64])))
    with (path/'jahre.csv').open('w',newline='') as f:
        w = csv.writer(f)
        w.writerow(['steps','year','cost','holding','scrap_k','positive','missed','weight','return'])
        model.learn(total_timesteps=steps,callback=Track(path,w))
    env.close()


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ordner",type=Path)
    parser.add_argument("--seed",type=int,choices=SEEDS)
    args = parser.parse_args()
    for seed in SEEDS if args.seed is None else (args.seed,):
        train(args.ordner,seed)
