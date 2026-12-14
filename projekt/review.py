"""Unabhängige Prüfung mit zwölf Wochen Vorlauf und 500 neuen Jahrespfaden."""
from pathlib import Path
from dataclasses import replace, asdict
import json
import argparse
import numpy as np
import pandas as pd
import torch
from inventory import Config, Scenario, RocheInventoryEnv
from baselines import SAP, Forecast, tune
from evaluate import annual, summarize, paired, load
from train import VALID
from stable_baselines3 import PPO, A2C

OUT = Path("review")
BURN = 12
NEW = range(3_000_000,3_000_500)
SEEDS = [742,194,2026]
MODES = ("basis","eingang","abrufe","lieferzeit","prognose","druck","stabil")
POLICIES = ["SAP","Forecast","PPO"]


def config(mode):
    if mode not in MODES:
        raise ValueError(mode)
    return Config(horizon=BURN+52, on_receipt=mode=="eingang",
                  fixed_version=mode=="druck", long_lead=mode=="lieferzeit",
                  p_notice=0. if mode=="stabil" else .02)


def scenarios(mode, seeds=NEW):
    cfg = config(mode)
    out = []
    for seed in seeds:
        x=Scenario.sample(np.random.default_rng(seed),cfg)
        rng=np.random.default_rng([seed,805])
        if mode=="lieferzeit":
            x=replace(x,lead_draw=rng.integers(3,9,size=cfg.horizon))
        if mode=="abrufe":
            # Zusätzliche Nullwochen. E[D] bleibt 20, die Fehlerstreuung steigt.
            x=replace(x,demand=x.demand*(.96/.60)*(rng.random(cfg.horizon)<.60/.96))
        if mode=="prognose":
            x=replace(x,forecasts=.8*x.forecasts)
        out.append(x)
    return out


def run(policy,rule,mode,paths,seeds=NEW):
    cfg=config(mode)
    envs=[RocheInventoryEnv(cfg) for _ in seeds]
    obs=np.stack([e.reset(seed=s,options={"scenario":p})[0] for e,s,p in zip(envs,seeds,paths)])
    is_net=isinstance(rule,(PPO,A2C))
    rows=[]
    for t in range(cfg.horizon):
        actions=rule.predict(obs,deterministic=True)[0] if is_net else [rule(e) for e in envs]
        for j,(e,a) in enumerate(zip(envs,actions)):
            obs[j],r,_,_,d=e.step(a)
            assert abs(e.position-(d["position"]+d["order"]-d["demand"]-d["scrap"]))<1e-6
            assert d["net_start"] <= cfg.capacity+1e-6
            if t >= BURN:
                d["week"]-=BURN
                d.pop("cumulative_chf")
                d.pop("service_level")
                for k in ["deferred","obsolete_incoming"]:
                    d.setdefault(k,0.)
                rows.append(dict(policy=policy,seed=seeds[j],**d))
    f=pd.DataFrame(rows)
    f["cumulative_chf"]=f.groupby("seed").total_chf.cumsum()
    return f.sort_values(["seed","week"])


def totals(df):
    y=annual(df)
    keyed=df.assign(has_backlog=df.backlog>0, deferred_week=df.deferred>1e-8).groupby(["policy","seed"])
    extra=keyed.agg(deferred_weeks=("deferred_week","sum"),returned=("deferred","sum"),
                    obsolete_incoming=("obsolete_incoming","sum"),peak=("net_start","max"))
    y=y.join(extra,on=["policy","seed"])
    y["complete_year_pct"]=100*(y.backlog_weeks==0)
    return y


def check(mode, rules, paths):
    data=pd.concat([run(k,v,mode,paths) for k,v in rules.items()],ignore_index=True)
    for col in ["demand","lead_draw","countdown","f0","f1","f2","f3","f4"]:
        assert data.groupby(["seed","week"])[col].nunique().max()==1
    ref=data.query("policy=='SAP'")
    exo=dict(mode=mode,mean=ref.demand.mean(),sd=ref.demand.std(),
             zero_pct=100*(ref.demand==0).mean(),draw=ref.lead_draw.mean(),
             changes=ref.change.sum()/len(NEW),bias_pct=100*(ref.f0.sum()/ref.demand.sum()-1))
    for h in range(5):
        target=ref.groupby("seed").demand.shift(-h)
        exo[f"wape{h}"]=100*(ref[f"f{h}"]-target).abs().sum()/target.sum()
    years=totals(data)
    # Die ersten 100 unveränderten Test-Seeds stehen für die Animation bereit.
    example=data[data.seed<NEW.start+100].copy()
    example.to_csv(OUT/f"{mode}_wochen.csv.gz",index=False,compression={"method":"gzip","mtime":0})
    years.to_csv(OUT/f"{mode}_jahre.csv",index=False)
    summ=summarize(years)
    summ["p95_chf"]=years.groupby("policy").total_chf.quantile(.95)
    print(mode, summ[["total_chf","otif_pct","fill_pct","backlog_weeks","clipped","deferred_weeks"]].round(2).to_string(),flush=True)
    return summ.reset_index().assign(mode=mode),paired(years).assign(mode=mode),exo


def run_review(part):
    OUT.mkdir(exist_ok=True)
    torch.set_num_threads(1)
    if part=="retune":
        selected,grid=tune(VALID,Config(on_receipt=True))
        (OUT/"eingang_regeln.json").write_text(json.dumps({k:asdict(v) for k,v in selected.items()},indent=2))
        pd.DataFrame(grid).to_csv(OUT/"eingang_validierung.csv",index=False)
        print(selected)
        return
    modes={"base":[m for m in MODES if m!="eingang"],"receipt":["eingang"]}[part]
    if part=="receipt":
        settings=json.loads((OUT/"eingang_regeln.json").read_text())
        prefix="receipt_"
    else:
        settings=json.loads(Path("results/selection.json").read_text())
        prefix=""
    rules={"SAP":SAP(**settings["SAP"]), "Forecast":Forecast(**settings["Forecast"]),
           "PPO":load(prefix+"ppo_B_250_742")}
    tables,intervals,design,variation=[],[],[],[]
    for mode in modes:
        paths=scenarios(mode)
        means,ci,meta=check(mode,rules,paths)
        tables.append(means)
        intervals.append(ci)
        design.append(meta)
        if mode in ("basis","eingang"):
            for seed in SEEDS:
                name=f"{prefix}ppo_B_250_{seed}"
                scores=pd.read_csv(f"results/{name}_valid.csv")
                if seed==742:
                    y=pd.read_csv(OUT/f"{mode}_jahre.csv").query("policy=='PPO'")
                else:
                    y=totals(run("PPO",load(name),mode,paths))
                y.to_csv(OUT/f"{mode}_ppo_{seed}.csv",index=False)
                variation.append(dict(mode=mode,seed=seed,steps=int(scores.loc[scores.mean_chf.idxmin(),"steps"]),
                                      val_chf=scores.mean_chf.min(),**summarize(y).iloc[0].to_dict()))
    pd.concat(tables).to_csv(OUT/f"{part}_kpi.csv",index=False)
    pd.concat(intervals).to_csv(OUT/f"{part}_intervalle.csv",index=False)
    pd.DataFrame(design).to_csv(OUT/f"{part}_daten.csv",index=False)
    pd.DataFrame(variation).to_csv(OUT/f"{part}_seeds.csv",index=False)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--part",choices=["retune","base","receipt","all"],default="all")
    arg=parser.parse_args().part
    for part in (["retune","base","receipt"] if arg=="all" else [arg]):
        run_review(part)
