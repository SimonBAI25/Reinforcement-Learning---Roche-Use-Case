"""Werte des gespeicherten PPO-Actors und Critics. Nur Auswertung, keine Updates."""

import numpy as np
import pandas as pd
import torch
from actor_critic import FINAL_AC
from inventory import RocheInventoryEnv
from review import BURN, config, load, scenarios


@torch.no_grad()
def evaluate_week(model, observations):
    batch = model.policy.obs_to_tensor(observations)[0]
    p = model.policy.get_distribution(batch).distribution.probs.cpu().numpy()
    v = model.policy.predict_values(batch).flatten().cpu().numpy()
    return p, v


def nachvollziehen(n=100):
    """Je Jahr 12 Vorlaufwochen und 52 Messwochen, V in der Trainingsskala.

    Für den letzten Schritt den Folgezustand vor dem Reset verwenden.
    Der Zeitabbruch im Simulator ist kein ökonomischer Endzustand.
    """
    model = load("receipt_ppo_B_250_742")
    model.policy.set_training_mode(False)
    seeds = list(FINAL_AC)[:n]
    envs = [RocheInventoryEnv(config("eingang")) for _ in seeds]
    x = np.stack([env.reset(seed=seed, options={"scenario":path})[0]
                  for env, seed, path in zip(envs, seeds, scenarios("eingang", seeds))])
    rows = []
    probs, v = evaluate_week(model, x)
    for i in range(BURN + 52):
        best = probs.argmax(axis=1)
        transitions = [env.step(int(action)) for env, action in zip(envs, best)]
        x = np.stack([tr[0] for tr in transitions])
        next_probs, next_v = evaluate_week(model, x)
        if i >= BURN:
            for j, (obs, reward, term, trunc, d) in enumerate(transitions):
                assert not term and trunc == (i == BURN + 51)
                delta = reward * .1 + model.gamma * float(next_v[j]) - float(v[j])
                rows.append(dict(seed=seeds[j], week=i-BURN+1, net=d["net_start"],
                                 inbound=d["position"]-d["net_start"], f0=d["f0"], f4=d["f4"],
                                 order=d["order"], lead=d["lead"], demand=d["demand"],
                                 remaining=d["net_end"], cost=d["total_chf"], r=reward,
                                 r_train=reward*.1, v=float(v[j]), v_next=float(next_v[j]),
                                 td=delta, **{f"p{a*10}":float(p) for a,p in enumerate(probs[j])}))
        probs, v = next_probs, next_v
    return pd.DataFrame(rows).sort_values(["seed","week"]).reset_index(drop=True)


def verify(df):
    logged = pd.read_csv("vergleich/wochen.csv.gz").query("policy == 'PPO_742'").sort_values(["seed","week"])
    assert len(df) == len(logged) == 5200
    np.testing.assert_allclose(df[["seed","week","demand","order","remaining","cost"]],
                               logged[["seed","week","demand","order","net_end","total_chf"]],atol=1e-7)
    p = df[[f"p{a * 10}" for a in range(7)]].to_numpy()
    np.testing.assert_allclose(p.sum(axis=1),1,atol=1e-6)
    np.testing.assert_array_equal(10*p.argmax(axis=1),df.order)
    np.testing.assert_allclose(df.td, -df.cost/10000 + .99*df.v_next - df.v, atol=1e-7)
    before = df.loc[df.week < 52, "v_next"]
    after = df.loc[df.week > 1, "v"]
    np.testing.assert_allclose(before, after, atol=1e-6)


def vergleiche():
    """Gepaarter Zusatzvergleich zur Frage nach Kosten und Abfall."""
    data = pd.read_csv("vergleich/jahre.csv")
    indices = np.random.default_rng(189).integers(0,500,size=(10000,500))
    rows = []
    for field in ["total_chf","scrap_units"]:
        x = data.pivot(index="seed",columns="policy",values=field)
        assert x.shape == (500,9) and not x.isna().any().any()
        for k in ["PPO_742","A2C_742","Forecast","Service"]:
            for ref in ["SAP","Forecast"]:
                if ref == k:
                    continue
                diff = (x[k]-x[ref]).to_numpy()
                lo, hi = np.quantile(diff[indices].mean(axis=1),[.025,.975])
                rows.append(dict(metric=field, policy=k, reference=ref, delta=diff.mean(), lo=lo, hi=hi))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    torch.set_num_threads(1)
    df = nachvollziehen()
    verify(df)
    df.head(52).to_csv("vergleich/lernbeispiel.csv",index=False)
    print(df.head(5).T)
    extras = vergleiche()
    extras.to_csv("vergleich/kosten_und_ausschuss.csv",index=False)
    print(extras)
