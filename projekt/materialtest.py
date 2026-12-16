"""Auswahl vor dem Test abschliessen. Jahrespaare, Intervalle und Lagerbeispiele erzeugen."""
import argparse
import json
import shutil
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from stable_baselines3 import PPO
from weiterlernen import (BASE, ROOT, START, OUTPUT, END, VAL, TEST, PENALTIES, choose, metrics)
from baselines import SAP, Forecast
from review import run, scenarios, totals

NAMES = ["Fix", "Forecast", "Service", "Bisher", "Kosten", "Material"]
MEASURES = ["total_chf", "scrap_pcs", "otif_pct", "backlog_weeks", "mean_inventory",
            "orders", "holding_chf", "backlog_chf", "scrap_chf", "fill_pct"]


def freeze(source, out):
    scores = pd.concat([pd.read_csv(source/f"lauf_{q}/valid.csv") for q in PENALTIES])
    assert len(scores) == 36 and scores.groupby("penalty").steps.max().eq(END).all()
    choices = choose(scores)
    out.mkdir(exist_ok=False, parents=True)
    scores.to_csv(out/"validierung.csv", index=False)
    (out/"auswahl.json").write_text(json.dumps(choices, indent=2)+"\n")
    for k, par in choices.items():
        path = source / f"lauf_{par['penalty']}"
        shutil.copyfile(path/f"ppo_{par['steps']}.zip", out/f"{k}.zip")
    logs = pd.concat([pd.read_csv(source/f"lauf_{q}/train.csv").assign(penalty=q)
                      for q in PENALTIES], ignore_index=True)
    logs.to_csv(out/"training.csv.gz", index=False, compression=dict(method="gzip",mtime=0))
    print("Auswahl eingefroren", choices, flush=True)


def rules(out):
    js = json.loads((ROOT/"review/eingang_regeln.json").read_text())
    reserve = json.loads((ROOT/"servicecheck/auswahl.json").read_text())["Mit_Puffer"]
    return dict(Fix=SAP(**js["SAP"]), Forecast=Forecast(**js["Forecast"]), Service=Forecast(**reserve),
                Bisher=PPO.load(BASE, device="cpu"), Kosten=PPO.load(out/"Kosten.zip", device="cpu"),
                Material=PPO.load(out/"Material.zip", device="cpu"))


def intervals(y):
    """Neues Verfahren minus Vergleich. Ziehung ganzer gepaarter Jahre."""
    vals = {name: x.sort_values("seed").set_index("seed")[MEASURES]
            for name, x in y.groupby("policy")}
    rng = np.random.default_rng(3141)
    # Jede Bootstrap-Zeile enthält die Häufigkeiten der gezogenen Jahrespaare.
    weights = rng.multinomial(len(TEST), np.full(len(TEST),1/len(TEST)), size=10000)/len(TEST)
    rows = []
    for k in ("Kosten", "Material"):
        for b in NAMES[:4]+(["Kosten"] if k == "Material" else []):
            delta = vals[k] - vals[b]
            lo, hi = np.quantile(weights @ delta.values, [.025,.975], axis=0)
            for j,m in enumerate(MEASURES):
                rows.append([k,b,m,delta[m].mean(),lo[j],hi[j]])
    return pd.DataFrame(rows,columns=["policy","reference","metric","diff","lo","hi"])


def events_for_demo(events):
    # Lehrbeispiele für drei mögliche Ausgänge. Auswahl nach dem Test, nie für Modellwahl.
    p = events.pivot(index=["seed","week"],columns="policy",values="scrap")
    delta = (p.Bisher - p.Material).round(5)
    # Bei den Beispielen mit unterschiedlichem Ausschuss bedienen beide dieselbe Nachfrage.
    common = (p.Bisher > .05) & (p.Material > .05)
    def median_key(mask):
        ids = delta[mask]
        if not len(ids):
            raise ValueError("Kein geeignetes Beispiel")
        mid = ids.median()
        dist = (p.Bisher[mask]-p.Bisher[mask].median()).abs()
        rank = pd.DataFrame(dict(delta=(ids-mid).abs(), level=dist))
        return rank.sort_values(["delta","level"], kind="stable").index[0]
    keys = [median_key((delta>0)&common),median_key((delta<0)&common),
            median_key((delta==0)&(p.Bisher>0))]
    keys += [key for key in p.index[:12] if key not in keys]
    examples = []
    for seed,week in keys:
        df = events[(events.seed==seed)&(events.week==week)].set_index("policy")
        ex = dict(year=int(seed-TEST.start+1), week=int(week),
                  demand=round(df.demand.iloc[0]*1000,4), methods={})
        for name in NAMES:
            ex["methods"][name] = [round(float(df.loc[name,col])*1000,4)
                                   for col in ("net_start","on_time","backlog","scrap","receipt","order")]
        examples.append(ex)
    return examples


def data_for_demo(y, events, choices):
    kpi = y.groupby("policy")[MEASURES].mean()
    matrix = events.pivot(index=["seed","week"], columns="policy",values="scrap")
    change = (matrix.Material-matrix.Bisher).round(5)
    counts = [int((change<0).sum()),int((change==0).sum()),int((change>0).sum())]
    return dict(n=len(TEST), counts=counts, choices=choices, stats=kpi.round(6).to_dict("index"),
                cases=events_for_demo(events))


def evaluate(out, *, check=False):
    js = json.loads((out/"auswahl.json").read_text())
    valid = pd.read_csv(out/"validierung.csv")
    assert choose(valid) == js
    paths = scenarios("eingang", TEST)
    plans = rules(out)
    if check:
        vp = scenarios("eingang", VAL)
        for name, par in js.items():
            assert plans[name].num_timesteps == par["steps"]
            tag = valid[(valid.penalty==par["penalty"]) & (valid.steps==par["steps"])].iloc[0]
            for key,val in metrics(plans[name],vp).items():
                np.testing.assert_allclose(val,tag[key],atol=1e-6)
        assert plans["Bisher"].num_timesteps == START
    annual, examples = [], []
    for k, plan in plans.items():
        w = run(k, plan, "eingang", paths, TEST)
        ext = w[["seed","week","demand","lead_draw","countdown","f0","f1","f2","f3","f4"]].reset_index(drop=True)
        if not annual:
            first = ext
        pd.testing.assert_frame_equal(first,ext)
        np.testing.assert_allclose(w.total_chf, 800*(w.order>0)+15*(w.inventory+w.deferred)+250*w.backlog+60*w.scrap)
        a = totals(w)
        a["scrap_pcs"] = a.scrap_units*1000
        annual.append(a[["policy","seed","changes",*MEASURES]])
        examples.append(w.loc[w.change==1,["policy","seed","week","net_start","receipt","demand",
                                          "on_time","order","scrap","backlog","total_chf"]])
    years = pd.concat(annual, ignore_index=True)
    events = pd.concat(examples, ignore_index=True)
    diff = intervals(years)
    stats = years.groupby("policy",sort=False)[MEASURES].mean().reset_index()
    print(stats.iloc[:,:7].round(3).to_string(index=False))
    payload = data_for_demo(years,events,js)
    for f,table in [("jahre.csv",years), ("wechsel.csv",events), ("ergebnis.csv",stats),
                    ("differenzen.csv",diff)]:
        if check:
            pd.testing.assert_frame_equal(pd.read_csv(out/f),table,check_dtype=False,rtol=1e-8,atol=1e-6)
        else:
            table.to_csv(out/f,index=False)
    if check:
        assert json.loads((out/"lager.json").read_text()) == payload
        print("Neue Auswertung geprüft. 6 Verfahren, 1’000 Jahrespaare, alle 312’000 Messwochen.")
    else:
        (out/"lager.json").write_text(json.dumps(payload,indent=2)+"\n")


if __name__ == "__main__":
    torch.set_num_threads(1)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quelle", type=Path, help="Neue Trainingsläufe mit Unterordnern lauf_0, lauf_180, lauf_600")
    parser.add_argument("--ziel", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if args.quelle:
        freeze(args.quelle, args.ziel)
    evaluate(args.ziel, check=args.quelle is None)
