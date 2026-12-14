"""Unabhängige Rekonstruktion der Kosten und KPI aus den Ergebnisdateien."""
from pathlib import Path
import numpy as np
import pandas as pd
from dashboard import MODES

R=Path("review")


def check():
    cnt=0
    for m in MODES+["service"]:
        weekly=pd.read_csv(R/f"{m}_wochen.csv.gz")
        years=pd.read_csv(R/f"{m}_jahre.csv")
        n=1 if m=="service" else 3
        assert len(weekly)==5200*n and len(years)==500*n
        assert not weekly.duplicated(["policy","seed","week"]).any()
        assert sorted(years.seed.unique())==list(range(3000000,3000500))
        weekly=weekly.sort_values(["policy","seed","week"])
        same=weekly.groupby(["seed","week"])
        assert same[["demand","countdown","lead_draw","f0","f1","f2","f3","f4"]].nunique().max().max()==1
        assert weekly.net_start.max()<=150.00001 and weekly.net_start.min()>-np.inf
        assert set(weekly.order.unique())<=set(range(0,61,10))
        np.testing.assert_allclose(weekly.net_end,weekly.net_start-weekly.demand-weekly.scrap+weekly.obsolete_incoming,atol=1e-7)
        computed=800*(weekly.order>0)+15*(weekly.inventory+weekly.deferred)+250*weekly.backlog+60*weekly.scrap
        np.testing.assert_allclose(weekly.total_chf,computed,atol=1e-7)
        keyed=weekly.groupby(["policy","seed"])
        prev=keyed.net_end.shift(1)
        seen=prev.notna()
        np.testing.assert_allclose(weekly.net_start[seen],(prev+weekly.receipt)[seen],atol=1e-7)
        y=years[years.seed<3000100].sort_values(["policy","seed"])
        np.testing.assert_allclose(y.total_chf,keyed.total_chf.sum())
        np.testing.assert_allclose(y.otif_pct,100*keyed.otif.mean())
        np.testing.assert_allclose(y.fill_pct,100*keyed.on_time.sum()/keyed.demand.sum())
        np.testing.assert_allclose(y.backlog_weeks,keyed.stockout.sum())
        np.testing.assert_allclose(years.total_chf,years.order_chf+years.holding_chf+years.backlog_chf+years.scrap_chf)
        print(m, len(weekly),"Wochen,",len(years),"Jahreswerte geprüft")
        cnt+=len(weekly)
    print(cnt,"Wochen insgesamt")
    for name in ['basis','eingang']:
        for seed in [742,194,2026]:
            model=("receipt_" if name=="eingang" else "")+f"ppo_B_250_{seed}"
            t=pd.read_csv(f"results/{model}_train.csv")
            assert sorted(t.scenario_seed)==list(range(10000)) and t.steps.max()==520000
            assert Path(f"models/{model}.zip").is_file()
    print("Sechs Trainingsprotokolle vollständig.")


if __name__=="__main__":
    check()
