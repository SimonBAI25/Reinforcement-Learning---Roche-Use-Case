"""Testauswertung inklusive paarweiser Unsicherheit und Kostenvariation."""
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from stable_baselines3 import PPO
from baselines import SAP_S, SAP, Forecast, tune
from inventory import Config, RocheInventoryEnv
from train import RESULTS, MODEL_DIR, VALID, TEST, RATES

FEATURES = ["total_chf", "otif_pct", "fill_pct", "backlog_weeks", "mean_inventory",
            "scrap_chf", "backlog_chf", "order_chf", "holding_chf"]


def simulate(name, rule, cfg=Config(), seeds=TEST, mask=False):
    """Eine Jahresgruppe. Die PPO-Inferenz ist deterministisch und gebündelt."""
    envs = [RocheInventoryEnv(cfg) for _ in seeds]
    obs = np.stack([e.reset(seed=s)[0] for e,s in zip(envs,seeds)])
    rows = []
    for _ in range(cfg.horizon):
        if isinstance(rule, PPO):
            if mask:
                obs[:,[11,14]] = 0.
            actions = rule.predict(obs, deterministic=True)[0]
        else:
            actions = [rule(e) for e in envs]
        for i,(env,act,seed) in enumerate(zip(envs, actions, seeds)):
            obs[i], reward, _, _, info = env.step(act)
            rows.append(dict(policy=name, seed=seed, reward=reward, **info))
    return pd.DataFrame(rows).sort_values(["seed","week"]).reset_index(drop=True)


def annual(weeks):
    df = weeks.assign(orders=(weeks.order>0).astype(int),
                      clipped=(weeks.order<weeks.requested).astype(int))
    years = df.groupby(["policy","seed"],sort=False).agg(
        total_chf=("total_chf","sum"), otif_pct=("otif","mean"),
        demand=("demand","sum"), on_time=("on_time","sum"),
        backlog_weeks=("stockout","sum"), mean_inventory=("inventory","mean"),
        scrap_chf=("scrap_chf","sum"), backlog_chf=("backlog_chf","sum"),
        order_chf=("order_chf","sum"), holding_chf=("holding_chf","sum"),
        scrap_units=("scrap","sum"), orders=("orders","sum"), clipped=("clipped","sum"),
        changes=("change","sum"), backlog_end=("backlog","last"),
        max_backlog=("backlog","max"), mean_backlog=("backlog","mean")).reset_index()
    years["fill_pct"] = 100 * years.on_time/years.demand
    years["otif_pct"] *= 100
    return years


def summarize(years):
    return years.drop(columns=["seed"]).groupby("policy",sort=False).mean()


def paired(years):
    """Resampling ganzer Jahre, paarweise. Negative Kostendifferenz = PPO günstiger."""
    rng = np.random.default_rng(7341)
    n = years.seed.nunique()
    draws = rng.integers(n,size=(10000,n))
    rows = []
    for key in FEATURES:
        group = years.pivot(index="seed",columns="policy",values=key)
        for a,b in [("PPO","SAP"),("PPO","Forecast"),("Forecast","SAP")]:
            dx = (group[a]-group[b]).to_numpy()
            low,high = np.quantile(dx[draws].mean(axis=1),[.025,.975])
            rows.append(dict(metric=key, a=a, b=b, mean_diff=dx.mean(),
                             ci_low=low, ci_high=high, years_a_lower=int((dx<0).sum())))
    return pd.DataFrame(rows)


def choose_ppo():
    winners = []
    for run,lr in RATES.items():
        name = f"ppo_{run}_250_742"
        scores = pd.read_csv(RESULTS / f"{name}_valid.csv")
        row = scores.loc[scores.mean_chf.idxmin()]
        winners.append(dict(name=name, learning_rate=lr, steps=int(row.steps),
                            val_chf=float(row.mean_chf)))
    return min(winners,key=lambda x:x["val_chf"]), winners


def load(name):
    return PPO.load(MODEL_DIR / name, device="cpu")


def example_seed(data):
    # Auswahl vorab nur anhand exogener Ereignisse. Keine Auswahl nach Ersparnis.
    one = data.query("policy=='SAP' and change==1").groupby("seed").week.agg(["size","first"])
    return int(one[(one["size"]==1) & one["first"].between(12,40)].index.min())


def evaluate(reuse=False, sensitivity=True):
    torch.set_num_threads(1)
    if reuse:
        meta = json.loads((RESULTS/"selection.json").read_text())
        rules = {"SAP":SAP(**meta["SAP"]), "Forecast":Forecast(**meta["Forecast"])}
    else:
        rules, trials = tune(VALID)
        pd.DataFrame(trials).to_csv(RESULTS/"heuristic_validation.csv",index=False)
        best, runs = choose_ppo()
        meta = dict(SAP=vars(rules["SAP"]), SAP_s=SAP_S, Forecast=vars(rules["Forecast"]),
                    PPO=best, candidates=runs)
        (RESULTS/"selection.json").write_text(json.dumps(meta,indent=2))
    rules["PPO"] = load(meta["PPO"]["name"])
    weeks = pd.concat([simulate(k,v) for k,v in rules.items()],ignore_index=True)
    reference = weeks[weeks.policy=="SAP"]
    for _,part in weeks.groupby("policy"):
        for col in ["demand","countdown","lead_draw","f0","f1","f2","f3","f4"]:
            np.testing.assert_array_equal(part[col].values, reference[col].values)
    years = annual(weeks)
    summary = summarize(years)
    print(meta, "\n",summary.round(3).to_string())
    weeks.to_csv(RESULTS/"weeks.csv.gz",index=False,compression={"method":"gzip","mtime":0})
    years.to_csv(RESULTS/"years.csv",index=False)
    summary.to_csv(RESULTS/"kpi.csv")
    paired(years).to_csv(RESULTS/"paired.csv",index=False)
    weeks[weeks.seed==example_seed(weeks)].to_csv(RESULTS/"example.csv",index=False)

    # Intervention 1. Gleiche Eingangslage, Information über Wechsel ausgeblendet.
    # Intervention 2. Eigenständiger Jahrespfad mit maskierter Ankündigung.
    blind = simulate("PPO_blind", rules["PPO"], mask=True)
    annual(blind).to_csv(RESULTS/"blind_years.csv",index=False)
    effects = []
    for seed in TEST:
        e = RocheInventoryEnv()
        obs = e.reset(seed=seed)[0]
        for t in range(e.cfg.horizon):
            full = int(rules["PPO"].predict(obs,deterministic=True)[0])
            if e.tau:
                masked = obs.copy()
                masked[[11,14]] = 0.
                alt = int(rules["PPO"].predict(masked,deterministic=True)[0])
                effects.append(dict(seed=seed, week=t+1, countdown=e.tau,
                                    order=10*min(full,e.max_action),
                                    no_signal=10*min(alt,e.max_action)))
            obs = e.step(full)[0]
    pd.DataFrame(effects).to_csv(RESULTS/"switch_signal.csv",index=False)

    # Explorativ. Gleiche Regeln bei weniger restriktiver Platzreservierung.
    stress = []
    for cap in [150,180]:
        paths = weeks if cap == 150 else pd.concat(
            [simulate(k,v,Config(capacity=cap)) for k,v in rules.items()],ignore_index=True)
        stress.append(summarize(annual(paths)).reset_index().assign(capacity=cap))
    pd.concat(stress).to_csv(RESULTS/"capacity.csv",index=False)

    if sensitivity:
        rows = []
        for fee in [100,250,500]:
            repriced = years.copy()
            repriced.total_chf += repriced.backlog_chf*(fee/250-1)
            repriced.backlog_chf *= fee/250
            base = summarize(repriced).reset_index()
            base["penalty"] = fee
            rows.append(base)
            if fee != 250:
                agent = load(f"ppo_B_{fee}_742")
                new = annual(simulate("PPO_retrained", agent, Config(stockout=fee)))
                new.to_csv(RESULTS/f"years_ppo_{fee}.csv", index=False)
                rows.append(summarize(new).reset_index().assign(penalty=fee))
        pd.concat(rows).to_csv(RESULTS/"sensitivity.csv",index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--reuse",action="store_true",help="Gespeicherte Auswahl laden")
    parser.add_argument("--base-only",action="store_true",help="Ohne Sensitivitätsläufe")
    args = parser.parse_args()
    evaluate(args.reuse, not args.base_only)
