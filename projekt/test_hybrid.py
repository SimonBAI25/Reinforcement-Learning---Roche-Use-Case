"""Prüfungen zum 95-Prozent-Ziel und zur Trennung von Lernen und Bewertung."""
import unittest
import numpy as np
import pandas as pd
from baselines import Forecast
from hybrid95 import (Reserve, TRAIN, N, HORIZON, STEPS, P, GAP, OFFSETS, CAL, TEST,
                      score, encode, threshold, volume)
from inventory import Config, RocheInventoryEnv
from testlauf95 import pick, simulate, scenarios, BURN
from review import run, totals


class Neutral:
    def predict(self,obs,deterministic):
        return np.full(len(obs), OFFSETS.index(0)), None


class Checks(unittest.TestCase):
    def test_neutral_reproduces_rule(self):
        rule=Forecast(P,GAP)
        for s in range(4):
            e=RocheInventoryEnv(Config(on_receipt=True))
            x,_=e.reset(seed=s)
            for _ in range(HORIZON):
                y,point=encode(e,x)
                self.assertEqual(y.shape,(18,))
                self.assertEqual(volume(e.position,point,0),rule(e))
                self.assertTrue(all(0<=volume(e.position,point,k)<=6 for k in OFFSETS))
                x=e.step(rule(e))[0]

    def test_equal_paths(self):
        seeds=range(11800,11805)
        paths=scenarios('eingang',seeds)
        annual,demo=simulate(Neutral(),seeds,paths,True,True)
        ref=totals(run('Rule',Forecast(P,GAP),'eingang',paths,seeds))
        for key,field in [('cost','total_chf'),('holding','holding_chf'),('service','otif_pct')]:
            np.testing.assert_allclose(annual[key],ref[field])
        np.testing.assert_allclose(annual.scrap,1000*ref.scrap_units)
        np.testing.assert_allclose(demo.order,demo.neutral)
        self.assertEqual(len(demo),5*52)
        self.assertEqual(demo.n.iloc[0],BURN-4)
        p=paths[0]
        actual=p.demand[4:BURN]
        err=p.forecasts[:BURN-4,4]-actual
        self.assertAlmostEqual(demo.wape.iloc[0],100*abs(err).sum()/actual.sum())

    def test_no_future_leak(self):
        e=RocheInventoryEnv(Config(on_receipt=True))
        x,_=e.reset(seed=121)
        before=encode(e,x)[0]
        e.path.demand[:]=0
        e.path.lead_draw[:]=3
        e.path.forecasts[1:]=0
        np.testing.assert_array_equal(before,encode(e,e._observe())[0])

    def test_signal_and_timing(self):
        a=Reserve(0)
        x,_=a.reset()
        self.assertTrue(a.observation_space.contains(x))
        self.assertEqual(a.year,TRAIN)
        for _ in range(HORIZON):
            _,r,_,_,d=a.step(3)
            expected=score(d['total_chf'],d['holding_chf'],d['scrap'])+4000*(d['otif']==0)
            self.assertAlmostEqual(-r*10000,expected)
        a.reset()
        self.assertEqual(a.year,TRAIN+N)

    def test_eligibility_before_ranking(self):
        df=pd.DataFrame([['PPO','unzulässig',94.99,1,5],['PPO','ok',95.,2,4],
                         ['PPO','teuer',97.,3,3]],columns=['family','tag','lower','score','cost'])
        self.assertEqual(pick(df,'PPO'),'ok')
        with self.assertRaises(ValueError):
            pick(df.iloc[:1],'PPO')

    def test_disjoint(self):
        self.assertTrue(TRAIN+STEPS//52<=CAL.start<CAL.stop<=TEST.start)


if __name__=='__main__':
    unittest.main()
