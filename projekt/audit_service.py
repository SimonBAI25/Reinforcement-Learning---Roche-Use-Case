"""Prüfe Auswahl, Jahresvergleich und Wochenwerte der ergänzenden Serviceprüfung."""
from pathlib import Path
import json
from statistics import NormalDist
import numpy as np
import pandas as pd


def check():
    root = Path("servicecheck")
    read = lambda name: pd.read_csv(root / name)
    grid = read("auswahl.csv")
    selected = json.loads((root / "auswahl.json").read_text())
    assert len(grid)==36 and not grid.duplicated(["service","gap"]).any()
    limit = grid.otif_pct - NormalDist().inv_cdf(1-.05/36)*grid.se_pct
    np.testing.assert_allclose(grid.lower_pct, limit)
    for name,col in [("Mit_Puffer","lower_pct"),("Mittelwert","otif_pct")]:
        best = grid[grid[col]>=95].sort_values(["total_chf","service","gap"]).iloc[0]
        assert selected[name]==dict(service=best.service,gap=int(best.gap))

    years=read("testjahre.csv").set_index(["policy","seed"]).sort_index()
    scores=read("vergleich.csv").set_index("policy").sort_index()
    assert len(scores)==6 and len(years)==3000
    assert years.index.equals(pd.MultiIndex.from_product([scores.index,range(5_000_000,5_000_500)]))
    np.testing.assert_allclose(years.total_chf,years[["order_chf","holding_chf","backlog_chf","scrap_chf"]].sum(axis=1))
    means=years.groupby("policy").mean()
    np.testing.assert_allclose(means,scores[means.columns])
    np.testing.assert_allclose(scores.p95_chf,years.total_chf.groupby("policy").quantile(.95))
    np.testing.assert_allclose(scores.jahre_ab_95_pct,100*years.otif_pct.ge(95).groupby("policy").mean())
    if selected["Mit_Puffer"]==selected["Mittelwert"]:
        pd.testing.assert_frame_equal(years.loc["Mit_Puffer"],years.loc["Mittelwert"])
    intervals=read("differenzen.csv")
    for d in intervals.itertuples():
        change=years.loc[d.policy,d.metric]-years.loc[d.reference,d.metric]
        np.testing.assert_allclose(d.delta,change.mean())
        assert d.lo<=d.delta<=d.hi

    w=read("wochen.csv.gz").sort_values(["policy","seed","week"])
    ids=["policy","seed"]
    assert not w.duplicated(ids+["week"]).any()
    assert w.groupby(ids).size().eq(52).all() and set(w.week)==set(range(1,53))
    assert w.groupby(["seed","week"])[["demand","f0","countdown"]].nunique().eq(1).all().all()
    assert w.obsolete_incoming.eq(0).all()
    inventory=w.net_end.clip(lower=0)+w.scrap
    backlog=(-w.net_end).clip(lower=0)
    reconstructed=800*w.order.gt(0)+15*(inventory+w.deferred)+250*backlog+60*w.scrap
    np.testing.assert_allclose(reconstructed,w.total_chf,atol=1e-7)
    w["full"]=w.net_end.ge(0).astype(float).where(w.demand.gt(0))
    weekly=w.groupby(ids)
    np.testing.assert_allclose(weekly.total_chf.cumsum(),w.cumulative_chf,atol=1e-7)
    test=years.loc[pd.MultiIndex.from_product([sorted(w.policy.unique()),range(5_000_000,5_000_100)])]
    np.testing.assert_allclose(test.total_chf,weekly.total_chf.sum())
    np.testing.assert_allclose(test.otif_pct,100*weekly.full.mean())
    print("Servicetest geprüft.",len(grid),"Varianten,",len(w),"Wochen,",len(years),
          "Jahreswerte einschliesslich der Kontrollauswahl.")
    

if __name__=="__main__":
    check()
