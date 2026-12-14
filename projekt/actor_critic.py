"""Explorativer A2C-Vergleich zum PPO-Projekt. Im Projektverzeichnis ausführen."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from stable_baselines3 import A2C
from stable_baselines3.common.vec_env import DummyVecEnv
from inventory import Config
from train import TrainingStream, Track, N_ENVS, TRAIN_YEARS, HORIZON, RESULTS, MODEL_DIR
from review import run, totals, scenarios, load, SEEDS, BURN
from baselines import SAP, Forecast
from servicecheck import compare

FINAL_AC = range(6_000_000, 6_000_500)
OUT = Path("vergleich")
STEPS = 13


def train(seed):
    """260 Übergänge pro A2C-Update. Ein Modell pro Start, Auswahl auf VALID."""
    cfg = Config(on_receipt=True)
    name = f"receipt_a2c_{seed}"
    vec = DummyVecEnv([lambda i=i: TrainingStream(i, cfg) for i in range(N_ENVS)])
    model = A2C("MlpPolicy", vec, n_steps=STEPS, learning_rate=0.0007,
                gamma=.99, gae_lambda=.95, ent_coef=.005, normalize_advantage=True,
                policy_kwargs=dict(net_arch=dict(pi=[64,64], vf=[64,64])),
                device="cpu", seed=seed)
    with (RESULTS/f"{name}_train.csv").open("w",newline="") as a, \
         (RESULTS/f"{name}_valid.csv").open("w",newline="") as b:
        curves, checks = csv.writer(a), csv.writer(b)
        curves.writerow(["steps","scenario_seed","episode_reward"])
        checks.writerow(["steps","mean_chf","mean_backlog_weeks"])
        model.learn(total_timesteps=TRAIN_YEARS*HORIZON, callback=Track(name,cfg,curves,checks))
    vec.close()


def forecast_quality(paths):
    """Nur Prognose/Bedarf-Paare desselben Messjahrs, ohne künftige Revisionen."""
    demand = np.array([p.demand[BURN:BURN+52] for p in paths])
    forecasts = np.array([p.forecasts[BURN:BURN+52] for p in paths])
    out = []
    for h in range(5):
        actual = demand[:, h:]
        errors = forecasts[:, :52-h, h] - actual
        out.append(dict(h=h, n=actual.size, mean_demand=actual.mean(),
                        wape_pct=100*np.abs(errors).sum()/actual.sum(),
                        bias_pct=100*errors.sum()/actual.sum()))
    return pd.DataFrame(out)


def evaluate():
    """Neue, paarweise identische Szenarien. Keine Regelanpassung anhand der Testwerte."""
    OUT.mkdir(exist_ok=True)
    pars = json.loads(Path("review/eingang_regeln.json").read_text())
    serv = json.loads(Path("servicecheck/auswahl.json").read_text())["Mit_Puffer"]
    plans = {"SAP":SAP(**pars["SAP"]), "Forecast":Forecast(**pars["Forecast"]),
             "Service":Forecast(**serv)}
    for i in SEEDS:
        plans[f"PPO_{i}"] = load(f"receipt_ppo_B_250_{i}")
        plans[f"A2C_{i}"] = A2C.load(MODEL_DIR/f"receipt_a2c_{i}",device="cpu")
    paths = scenarios("eingang",FINAL_AC)
    forecast_quality(paths).to_csv(OUT/"prognose.csv",index=False)
    results, examples = [], []
    for name, rule in plans.items():
        w = run(name,rule,"eingang",paths,FINAL_AC)
        visible = w[["seed","week","demand","lead_draw","countdown","f0","f1","f2","f3","f4"]].reset_index(drop=True)
        if not results:
            base = visible
        else:
            pd.testing.assert_frame_equal(visible,base)
        results.append(totals(w))
        if name in ("SAP","Forecast","Service","PPO_742","A2C_742"):
            fields=["policy","seed","week","demand","f0","countdown","net_end","receipt","order",
                    "requested","lead","scrap","total_chf","cumulative_chf","deferred","obsolete_incoming"]
            examples.append(w.loc[w.seed<FINAL_AC.start+100,fields])
    y = pd.concat(results,ignore_index=True)
    y.to_csv(OUT/"jahre.csv",index=False)
    m = y.drop(columns=["seed"]).groupby("policy").mean()
    m["p95_chf"] = y.groupby("policy").total_chf.quantile(.95)
    m["jahre_ab_95"] = y.otif_pct.ge(95).groupby(y.policy).sum()
    m.to_csv(OUT/"ergebnis.csv")
    compare(y,"Forecast").to_csv(OUT/"differenzen.csv",index=False)
    pd.concat(examples,ignore_index=True).to_csv(OUT/"wochen.csv.gz",index=False,compression={"method":"gzip","mtime":0})
    print(m[["total_chf","otif_pct","mean_inventory","scrap_chf","jahre_ab_95"]].round(3))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--reuse",action="store_true",help="Vorhandene A2C-Netze auswerten")
    args = parser.parse_args()
    torch.set_num_threads(1)
    if not args.reuse:
        for seed in SEEDS:
            train(seed)
    evaluate()
