"""Tests des Abschlussvergleichs und der Prognoseauswertung."""
from types import SimpleNamespace
import unittest
import numpy as np
from stable_baselines3 import A2C
from review import BURN, config, run, scenarios
from actor_critic import FINAL_AC, forecast_quality, STEPS, HORIZON, N_ENVS, TRAIN_YEARS
from servicecheck import FINAL
from inventory import RocheInventoryEnv


class TestFinal(unittest.TestCase):
    def test_horizons(self):
        d=np.arange(1,81,dtype=float)
        f=np.array([d[i:i+5] for i in range(68)])
        r=forecast_quality([SimpleNamespace(demand=d,forecasts=f)])
        self.assertEqual(r.n.tolist(),[52,51,50,49,48])
        np.testing.assert_allclose(r.wape_pct,0)

    def test_bias_can_cancel(self):
        d=np.full(80,20.)
        f=np.full((68,5),20.)
        f[BURN:BURN+52:2,0]=30
        f[BURN+1:BURN+52:2,0]=10
        r=forecast_quality([SimpleNamespace(demand=d,forecasts=f)])
        self.assertAlmostEqual(r.wape_pct[0],50.)
        self.assertAlmostEqual(r.bias_pct[0],0.)

    def test_test_window_and_budget(self):
        self.assertGreater(min(FINAL_AC),max(FINAL))
        self.assertEqual(len(FINAL_AC),500)
        self.assertEqual(TRAIN_YEARS*HORIZON//(N_ENVS*STEPS),2000)

    def test_a2c_evaluation(self):
        seeds=[6100001,6100002]
        paths=scenarios("eingang",seeds)
        env=RocheInventoryEnv(config("eingang"))
        model=A2C("MlpPolicy",env,seed=742,device="cpu")
        def replay():
            return run("A2C",model,"eingang",paths,seeds)
        a=replay()
        self.assertEqual(len(a),104)
        self.assertTrue(a.equals(replay()))
        self.assertTrue(a.order.isin(range(0,61,10)).all())
        env.close()
