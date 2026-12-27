"""Abschlusslauf aus Jahres- und Wochenwerten plus Trainingsprotokollen prüfen."""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from stable_baselines3 import A2C
from actor_critic import FINAL_AC, OUT, SEEDS, scenarios, forecast_quality, run
from servicecheck import compare
from train import MODEL_DIR, RESULTS
from review import load, totals
from baselines import SAP, Forecast


def check():
    torch.set_num_threads(1)
    y=pd.read_csv(OUT/"jahre.csv")
    w=pd.read_csv(OUT/"wochen.csv.gz")
    m=pd.read_csv(OUT/"ergebnis.csv",index_col="policy").sort_index()
    assert len(m)==9 and len(y)==4500 and len(w)==26000
    assert not y.duplicated(["policy","seed"]).any()
    assert not w.duplicated(["policy","seed","week"]).any()
    assert y.groupby("policy").seed.apply(lambda s:sorted(s)==list(FINAL_AC)).all()
    assert w.groupby(["seed","week"])[["demand","f0","countdown"]].nunique().eq(1).all().all()
    means=y.drop(columns="seed").groupby("policy").mean()
    np.testing.assert_allclose(means,m[means.columns],atol=1e-7)
    np.testing.assert_array_equal(m.jahre_ab_95,y.otif_pct.ge(95).groupby(y.policy).sum())
    np.testing.assert_allclose(m.p95_chf,y.groupby("policy").total_chf.quantile(.95))
    np.testing.assert_allclose(y.total_chf,y.order_chf+y.holding_chf+y.backlog_chf+y.scrap_chf)
    z=w.groupby(["policy","seed"])
    ref=y[y.policy.isin(w.policy.unique()) & (y.seed<FINAL_AC.start+100)].set_index(["policy","seed"]).sort_index()
    np.testing.assert_allclose(z.total_chf.sum(),ref.total_chf)
    full=w.net_end.ge(0).astype(float).where(w.demand.gt(0))
    np.testing.assert_allclose(100*full.groupby([w.policy,w.seed]).mean(),ref.otif_pct)
    cost=800*w.order.gt(0)+15*(w.net_end.clip(lower=0)+w.scrap+w.deferred)+250*(-w.net_end).clip(lower=0)+60*w.scrap
    np.testing.assert_allclose(cost,w.total_chf,atol=1e-7)
    pd.testing.assert_frame_equal(compare(y,"Forecast"),pd.read_csv(OUT/"differenzen.csv"))
    paths=scenarios("eingang",FINAL_AC)
    pd.testing.assert_frame_equal(forecast_quality(paths),pd.read_csv(OUT/"prognose.csv"))
    params = json.loads(Path('review/eingang_regeln.json').read_text())
    reserve = json.loads(Path('servicecheck/auswahl.json').read_text())['Mit_Puffer']
    plans = {'SAP': SAP(**params['SAP']), 'Forecast': Forecast(**params['Forecast']),
             'Service': Forecast(**reserve)}
    for start in SEEDS:
        for kind,base,step in [("PPO","receipt_ppo_B_250_",52000),("A2C","receipt_a2c_",26000)]:
            modelname=base+str(start)
            t=pd.read_csv(RESULTS/f"{modelname}_train.csv")
            v=pd.read_csv(RESULTS/f"{modelname}_valid.csv")
            assert sorted(t.scenario_seed)==list(range(10000)) and t.steps.max()==520000
            assert v.steps.tolist()==list(range(step,520001,step))
            model=load(modelname) if kind=="PPO" else A2C.load(MODEL_DIR/modelname,device="cpu")
            assert model.num_timesteps==v.loc[v.mean_chf.idxmin(),"steps"]
            policy=f"{kind}_{start}"
            plans[policy] = model
    # Für alle neun Verfahren jeden Jahreswert neu simulieren, auch ausserhalb der Demo.
    for policy, model in plans.items():
        part = run(policy, model, "eingang", paths, FINAL_AC)
        annual = totals(part).sort_values("seed").reset_index(drop=True)
        original = y[y.policy == policy].sort_values("seed").reset_index(drop=True)
        pd.testing.assert_frame_equal(annual, original, rtol=1e-9, atol=1e-7, check_dtype=False)
    print("Abschlussprüfung erfolgreich. 4’500 Jahreswerte und 234’000 Messwochen neu simuliert.")
    print("26’000 Demowochen, sechs Modelle, Prognosen und gepaarte Intervalle geprüft.")


if __name__ == "__main__":
    check()
