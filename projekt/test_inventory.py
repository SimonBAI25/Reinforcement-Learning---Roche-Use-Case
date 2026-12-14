"""Ausführbare Plausibilitäts- und Regressionstests."""
import unittest
import gymnasium as gym
from gymnasium.utils.env_checker import check_env
import numpy as np
from inventory import Config, Scenario, RocheInventoryEnv
from baselines import SAP, SAP_S, Forecast, lead_time_moments
from train import VALID, TEST, TRAIN_YEARS

ZERO = (0.,)*5


def fixed(demand, start=0., pipeline=ZERO, lags=None, times=None, **kw):
    n = len(demand)
    e = RocheInventoryEnv(Config(horizon=n, initial_net=start, initial_pipeline=pipeline, **kw))
    path = Scenario(np.array(demand), np.full((n+1,5),20.),
                    np.array(lags or [4]*n), np.array(times or [0]*(n+1)))
    e.reset(options={"scenario":path})
    return e


class TestInventory(unittest.TestCase):
    def test_api(self):
        check_env(RocheInventoryEnv(),skip_render_check=True)
        from stable_baselines3.common.env_checker import check_env as sb_check
        sb_check(RocheInventoryEnv())

    def test_backlog_and_older_orders_first(self):
        e = fixed([15,6,3],10,(8,7,0,0,0))
        a = e.step(0)[4]
        self.assertEqual((a["backlog"],a["on_time"],a["total_chf"]),(5,10,1250))
        b = e.step(0)[4]
        self.assertEqual((b["on_time"],b["receipt"],b["backlog"]),(3,8,3))
        c = e.step(0)[4]
        self.assertEqual((c["inventory"],c["backlog"],c["holding_chf"]),(1,0,15))

    def test_lead_and_no_overtaking(self):
        e = fixed([0]*6,lags=[5,3,4,4,4,4])
        logs = [e.step(a)[4] for a in (2,3,0,0,0,0)]
        self.assertEqual([r["lead"] for r in logs[:2]],[5,4])
        self.assertEqual([r["receipt"] for r in logs],[0]*5+[50])

    def test_notice_four_decisions(self):
        e = fixed([5]*5,50,(0,0,0,10,0),times=[4,3,2,1,0,0])
        logs = [e.step(0)[4] for _ in range(5)]
        self.assertEqual([x["scrap"] for x in logs],[0,0,0,30,0])
        self.assertEqual(logs[3]["total_chf"],30*(60+15))
        self.assertEqual(logs[4]["net_start"],10)
        self.assertEqual(logs[4]["inventory"],5)

    def test_capacity_reservation(self):
        e = fixed([0,0],129,(0,0,10,0,0))
        self.assertEqual(e.max_action,1)
        a,b = e.step(6)[4],e.step(6)[4]
        self.assertEqual((a["order"],b["order"],b["order_chf"]),(10,0,0))

    def test_terminal_and_bad_action(self):
        e = fixed([0])
        with self.assertRaises(ValueError):
            e.step(7)
        _,_,term,trunc,d = e.step(0)
        self.assertTrue(trunc and not term)
        self.assertIsNone(d["otif"])
        with self.assertRaises(gym.error.ResetNeeded):
            e.step(0)

    def test_random_mass_budget(self):
        rng = np.random.default_rng(987)
        for s in range(20):
            e = RocheInventoryEnv(Config(p_notice=.2))
            e.reset(seed=s)
            for _ in range(52):
                pos = e.position
                obs,r,_,_,d = e.step(int(rng.integers(7)))
                self.assertTrue(e.observation_space.contains(obs))
                self.assertAlmostEqual(pos+d["order"]-d["demand"]-d["scrap"],e.position)
                self.assertLessEqual(e.position,150+1e-8)
                self.assertAlmostEqual(-1000*r,sum(d[k+"_chf"] for k in ("order","holding","backlog","scrap")))
                self.assertAlmostEqual(d["net_end"],d["inventory"]-d["scrap"]-d["backlog"])
                self.assertIn(d["order"],range(0,61,10))

    def test_common_random_numbers(self):
        a,b = RocheInventoryEnv(), RocheInventoryEnv()
        a.reset(seed=123)
        b.reset(seed=123)
        for _ in range(52):
            x,y = a.step(0)[4],b.step(6)[4]
            for k in ("demand","lead_draw","countdown","f0","f4"):
                self.assertEqual(x[k],y[k])

    def test_moments_and_forecast(self):
        p = Scenario.sample(np.random.default_rng(574),Config(horizon=100000))
        self.assertAlmostEqual(p.demand.mean(),20,delta=.12)
        self.assertAlmostEqual(p.demand.std(),10,delta=.12)
        self.assertAlmostEqual((p.demand==0).mean(),.04,delta=.003)
        errors = [np.mean((p.demand[4:]-p.forecasts[4-h:len(p.demand)-h,h])**2)
                  for h in range(5)]
        self.assertTrue(np.all(np.diff(errors)>0))
        self.assertAlmostEqual(p.lead_draw.mean(),4,delta=.01)

    def test_policies_and_visibility(self):
        e = fixed([0,0],110)
        self.assertAlmostEqual(SAP_S,118.92434,places=4)
        self.assertEqual(SAP(60)(e),6)
        self.assertEqual(lead_time_moments(e)[0],80)
        forecast = Forecast(.95,40)
        x = forecast(e)
        e.path.demand[0] = 100
        e.path.lead_draw[0] = 5
        self.assertEqual(forecast(e),x)
        self.assertTrue(0 <= x <= 6)

    def test_split(self):
        self.assertTrue(TRAIN_YEARS < min(VALID) <= max(VALID) < min(TEST))
        self.assertEqual(len(TEST),100)


if __name__=="__main__":
    unittest.main()
