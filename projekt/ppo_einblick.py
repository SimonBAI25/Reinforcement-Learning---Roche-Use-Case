"""PPO-Verteilung vor der Losbegrenzung auf den sichtbaren Testpfaden."""
import numpy as np
import torch
from review import config, scenarios, NEW, BURN
from servicecheck import FINAL
from actor_critic import FINAL_AC
from inventory import RocheInventoryEnv


def probabilities(mode,table,model):
    # Dieselben Anfangsbedingungen und Pfade wie bei der Evaluation.
    seeds=list(FINAL_AC if mode=="kurs" else FINAL if mode=="service" else NEW)[:100]
    actual="eingang" if mode in ("service","kurs") else mode
    envs=[RocheInventoryEnv(config(actual)) for _ in seeds]
    paths=scenarios(actual,seeds)
    obs=np.stack([e.reset(seed=s,options={"scenario":p})[0] for e,p,s in zip(envs,paths,seeds)])
    logged=table[table.policy=="PPO"].sort_values(["seed","week"])
    assert np.array_equal(logged.seed.values,np.repeat(seeds,52))
    refs=logged[["requested","order","total_chf"]].to_numpy().reshape(100,52,3)
    out=[]
    model.policy.set_training_mode(False)
    with torch.no_grad():
        for t in range(BURN+52):
            tens=model.policy.obs_to_tensor(obs)[0]
            dist=model.policy.get_distribution(tens).distribution
            prob=dist.probs.cpu().numpy()
            choices=prob.argmax(axis=1)
            rows=[e.step(a) for e,a in zip(envs,choices)]
            obs=np.stack([r[0] for r in rows])
            if t<BURN:
                continue
            measured=[[r[4][k] for k in ("requested","order","total_chf")] for r in rows]
            np.testing.assert_allclose(measured,refs[:,t-BURN],rtol=1e-8,atol=1e-6)
            np.testing.assert_allclose(prob.sum(axis=1),np.ones(len(seeds)),atol=1e-6)
            out.append(np.rint(prob*1000).astype(int))
    return np.stack(out,axis=1).tolist()
