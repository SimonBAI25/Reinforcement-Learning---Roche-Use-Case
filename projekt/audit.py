"""Integritätsprüfungen und Reproduktion der Aussagen zum Artwork-Signal."""
from pathlib import Path
import numpy as np
import pandas as pd

R = Path(__file__).resolve().parent / "results"


def audit():
    ts = pd.read_csv(R/"weeks.csv.gz")
    years = pd.read_csv(R/"years.csv")
    summary = pd.read_csv(R/"kpi.csv",index_col="policy")
    assert len(ts) == 3*100*52 and len(years)==3*100
    assert not ts.duplicated(["seed","week","policy"]).any()
    for field in ["demand","lead_draw","countdown","f0","f1","f2","f3","f4"]:
        assert ts.groupby(["seed","week"])[field].nunique().max() == 1
    np.testing.assert_allclose(ts.total_chf,ts.order_chf+ts.holding_chf+ts.scrap_chf+ts.backlog_chf)
    np.testing.assert_allclose(ts.total_chf, -1000*ts.reward)
    np.testing.assert_allclose(ts.net_start-ts.demand-ts.scrap,ts.net_end,atol=1e-8)
    assert (ts.position+ts.order<=150.000001).all()
    assert (ts.lead[ts.order>0]>=ts.lead_draw[ts.order>0]).all()
    for policy, df in ts.groupby("policy"):
        costs=df.groupby("seed").total_chf.sum()
        np.testing.assert_allclose(costs.mean(),summary.loc[policy,"total_chf"])
        np.testing.assert_allclose(costs,years.query("policy==@policy").sort_values("seed").total_chf)
    effect = pd.read_csv(R/"switch_signal.csv")
    x = effect.merge(ts[ts.policy=="PPO"],on=["seed","week","countdown","order"],validate="one_to_one")
    assert len(x)==len(effect)
    extra = x.order - x.no_signal
    arrivals = extra[x.lead>=x.countdown].sum()
    print(f"Warnwochen {len(x)}, mehr {(extra>0).sum()}, gleich {(extra==0).sum()}, weniger {(extra<0).sum()}")
    print(f"Zusatzmenge ab Stichtag {arrivals} von {extra.sum()} Tsd. Stück ({arrivals/extra.sum():.2%})")
    blind = pd.read_csv(R/"blind_years.csv").set_index("seed").total_chf
    delta = years[years.policy=="PPO"].set_index("seed").total_chf - blind
    draws = np.random.default_rng(7341).choice(delta.to_numpy(),(10000,len(delta))).mean(axis=1)
    print("Signal minus ausgeblendetes Signal, CHF",delta.mean(),np.quantile(draws,[.025,.975]))
    print(summary[["total_chf","otif_pct","fill_pct","backlog_weeks","mean_inventory","scrap_chf"]].round(3).to_string())
    print("Datenprüfung erfolgreich.")


if __name__ == "__main__":
    audit()
