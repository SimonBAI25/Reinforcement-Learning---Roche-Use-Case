"""Vorschau ohne Server-Abhängigkeiten aus den Review-Dateien erzeugen."""
import html
from vorschlag import build as build_offer
import json
from lager.bauen import build as build_warehouse
import torch
from lernbeispiel import nachvollziehen, verify
from ppo_einblick import probabilities
from evaluate import load
from pathlib import Path
import pandas as pd
MODES=["basis","eingang","abrufe","lieferzeit","prognose","druck","stabil"]
DATA=Path("review")
COLUMNS=["net_end","receipt","order","requested","lead","scrap","total_chf","cumulative_chf","deferred","obsolete_incoming"]


def build():
    stats=pd.concat([pd.read_csv(DATA/f"{q}_kpi.csv") for q in ["base","receipt"]]+[pd.read_csv(DATA/"service_kpi.csv").assign(mode="eingang")])
    payload={}
    torch.set_num_threads(1)
    models={k:load(k+'ppo_B_250_742') for k in ("","receipt_")}
    extra=pd.read_csv("servicecheck/vergleich.csv").assign(mode="service")
    renamed={"PPO_742":"PPO","A2C_742":"A2C","Service":"Service_neu"}
    kurs=pd.read_csv("vergleich/ergebnis.csv").assign(mode="kurs").replace({"policy":renamed})
    stats=pd.concat([stats,extra,kurs],ignore_index=True)
    for mode in MODES+["service","kurs"]:
        df=pd.read_csv("vergleich/wochen.csv.gz").replace({"policy":renamed}) if mode=="kurs" else pd.read_csv("servicecheck/wochen.csv.gz" if mode=="service" else DATA/f"{mode}_wochen.csv.gz")
        if mode=="eingang":
            df=pd.concat([df,pd.read_csv(DATA/"service_wochen.csv.gz")],ignore_index=True)
        ref=df[df.policy=="SAP"].sort_values(["seed","week"])
        x={"d":ref[["demand","f0","countdown"]].round(4).to_numpy().reshape((100,52,3)).tolist(),"s":{},"p":{}}
        if mode=="kurs":
            learning = nachvollziehen()
            verify(learning)
            cols = ["net","inbound","f4","v","v_next","td"]
            x["theory"] = learning[cols].round(6).to_numpy().reshape(100,52,len(cols)).tolist()
            x["quality"]=pd.read_csv("vergleich/prognose.csv").round(5).to_dict("records")
            x["target"]=int(kurs.query("policy=='Service_neu'").jahre_ab_95.iloc[0])
        if mode=="service":
            y=pd.read_csv("servicecheck/testjahre.csv").query("policy=='Mit_Puffer'")
            x["servicecheck"]=[int(y.otif_pct.ge(95).sum()),int(y.backlog_weeks.eq(0).sum()),len(y)]
        for k,policy in df.groupby("policy"):
            rows=policy.sort_values(["seed","week"])
            assert len(rows)==5200 and rows.seed.nunique()==100
            stat=stats[(stats["mode"]==mode)&(stats.policy==k)].iloc[0]
            x["s"][k]={field:round(float(stat[field]),5) for field in ["total_chf","otif_pct","backlog_weeks","mean_inventory","scrap_chf","fill_pct","p95_chf","complete_year_pct"]}
            vals=rows[COLUMNS].round(4).to_numpy()
            x["p"][k]=vals.reshape(100,52,len(COLUMNS)).tolist()
        x["prob"]=probabilities(mode,df,models["receipt_" if mode in ("service","eingang","kurs") else ""])
        payload[mode]=x
    template=Path("dashboard.template.html").read_text(encoding="utf-8")
    template=template.replace("__WAREHOUSE__",html.escape(build_warehouse(),quote=True))
    template=template.replace("__OFFER__",html.escape(build_offer(),quote=True))
    text=template.replace("__PAYLOAD__",json.dumps(payload,separators=(',',':'),allow_nan=False))
    Path("Simulation.html").write_text(text,encoding="utf-8")


if __name__=="__main__":
    build()
