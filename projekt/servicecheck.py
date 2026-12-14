"""Unabhängiger Vergleich zweier Service-Auswahlverfahren. Keine Änderung der PPO-Gewichte."""
from pathlib import Path
from statistics import NormalDist
import json
import numpy as np
import pandas as pd
import torch
from review import run, scenarios, config, totals, summarize, load, BURN
from baselines import Forecast, SAP
from inventory import RocheInventoryEnv

OUT = Path("servicecheck")
CAL = range(4_000_000,4_000_250)
FINAL = range(5_000_000,5_000_500)
TARGET = 95.
GRID = tuple(Forecast(p,g) for p in [.95,.975,.99,.995,.999,.9999] for g in (0,10,20,30,40,50))
Z = NormalDist().inv_cdf(1 - .05 / len(GRID))


def measure(rule,path,seed):
    """Zwölf Wochen Vorlauf, dann 52 Messwochen wie im Test."""
    e=RocheInventoryEnv(config("eingang"))
    e.reset(seed=seed,options={"scenario":path})
    cost=0.
    full=n=0
    for t in range(e.cfg.horizon):
        row=e.step(rule(e))[4]
        if t>=BURN:
            cost+=row["total_chf"]
            if row["otif"] is not None:
                n+=1
                full+=row["otif"]
    if n==0:
        raise ValueError("Keine Bedarfswoche im Messfenster")
    return cost,100*full/n


def select(table):
    chosen={}
    for name,col in [("Mittelwert","otif_pct"),("Mit_Puffer","lower_pct")]:
        valid=table.loc[table[col]>=TARGET].sort_values(["total_chf","service","gap"])
        if valid.empty:
            raise ValueError("Keine Regel für das Serviceziel qualifiziert: "+name)
        best=valid.iloc[0]
        chosen[name]={"service":float(best.service),"gap":int(best.gap)}
    return chosen


def calibration():
    paths=scenarios("eingang",CAL)
    rows=[]
    for rule in GRID:
        annual=np.array([measure(rule,p,s) for p,s in zip(paths,CAL)])
        mu=annual[:,1].mean()
        se=annual[:,1].std(ddof=1)/np.sqrt(len(CAL))
        rows.append(dict(service=rule.service,gap=rule.gap,total_chf=annual[:,0].mean(),
                         otif_pct=mu,se_pct=se,lower_pct=mu-Z*se))
    table=pd.DataFrame(rows)
    table.to_csv(OUT/"auswahl.csv",index=False)
    chosen=select(table)
    (OUT/"auswahl.json").write_text(json.dumps(chosen,indent=2))
    return chosen


def compare(y,reference="Service_vorher"):
    by=y.set_index(["policy","seed"])
    seeds=sorted(y.seed.unique())
    rng=np.random.default_rng(189)
    reps=rng.integers(0,len(seeds),size=(10000,len(seeds)))
    pairs=[]
    for name in y.policy.unique():
        if name==reference:
            continue
        for field in ["total_chf","otif_pct","backlog_weeks","mean_inventory","scrap_chf"]:
            d=(by.loc[name][field]-by.loc[reference][field]).sort_index()
            if len(d)!=len(seeds) or not np.isfinite(d).all():
                raise ValueError("Die Vergleichsjahre sind unvollständig")
            lo,hi=np.quantile(d.to_numpy()[reps].mean(axis=1),[.025,.975])
            pairs.append(dict(policy=name,reference=reference,metric=field,delta=d.mean(),lo=lo,hi=hi))
    return pd.DataFrame(pairs)


def evaluate(chosen):
    pars=json.loads(Path("review/eingang_regeln.json").read_text())
    old=pd.read_csv("review/service_kpi.csv").iloc[0]
    rules={"SAP":SAP(**pars["SAP"]), "Forecast":Forecast(**pars["Forecast"]),
           "PPO":load("receipt_ppo_B_250_742"), "Service_vorher":Forecast(old.parameter,int(old.gap)),
           **{k:Forecast(**v) for k,v in chosen.items()}}
    paths=scenarios("eingang",FINAL)
    frames=[]
    sample=[]
    exogenous=None
    for name,rule in rules.items():
        w=run(name,rule,"eingang",paths,FINAL)
        visible=w[["seed","week","demand","lead_draw","countdown","f0","f1","f2","f3","f4"]].reset_index(drop=True)
        if exogenous is None:
            exogenous=visible
        else:
            pd.testing.assert_frame_equal(exogenous,visible)
        frames.append(totals(w))
        if name!="Mittelwert" or chosen["Mittelwert"]!=chosen["Mit_Puffer"]:
            cols=["policy","seed","week","demand","f0","countdown","net_end","receipt","order",
                  "requested","lead","scrap","total_chf","cumulative_chf","deferred","obsolete_incoming"]
            sample.append(w.loc[w.seed<FINAL.start+100,cols])
    pd.concat(sample,ignore_index=True).to_csv(OUT/"wochen.csv.gz",index=False,
                                               compression={"method":"gzip","mtime":0})
    years=pd.concat(frames,ignore_index=True)
    years.to_csv(OUT/"testjahre.csv",index=False)
    m=summarize(years)
    m["p95_chf"]=years.groupby("policy").total_chf.quantile(.95)
    m["jahre_ab_95_pct"]=100*years.otif_pct.ge(TARGET).groupby(years.policy).mean()
    m.to_csv(OUT/"vergleich.csv")
    compare(years).to_csv(OUT/"differenzen.csv",index=False)
    print(m[["total_chf","otif_pct","mean_inventory","backlog_weeks","complete_year_pct","jahre_ab_95_pct"]].round(3).to_string())


if __name__=="__main__":
    OUT.mkdir(exist_ok=True)
    torch.set_num_threads(1)
    chosen=calibration()
    print(chosen,flush=True)
    evaluate(chosen)
