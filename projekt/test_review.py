"""Gezielte Regressionstests für Erweiterungen und Datenqualität."""
from io import StringIO
import unittest
import numpy as np
import pandas as pd
from test_inventory import fixed
from inventory import Config, RocheInventoryEnv
from review import config,scenarios,NEW,SEEDS,BURN
from train import TEST, VALID, TRAIN_YEARS
from datencheck import analyze
from baselines import Forecast


class ReviewTests(unittest.TestCase):
    def test_receipt_limit(self):
        e=fixed([0,25,20],145,(30,0,0,0,0),on_receipt=True)
        e.step(0)
        self.assertEqual((e.net,e.arrival,e.deferred,e.pipeline[0]),(150,5,25,25))
        x=e.step(0)[4]
        self.assertEqual((x["inventory"],x["holding_chf"]),(125,150*15))
        self.assertEqual((e.net,e.arrival,e.deferred),(150,25,0))

    def test_fixed_print(self):
        e=fixed([0]*6,0,(0,0,10,20,0),times=[4,3,2,1,0,0,0],fixed_version=True)
        a=[e.step(j)[4] for j in (3,0,0,0,0,0)]
        self.assertEqual([x["scrap"] for x in a],[20,0,0,10,0,0])
        self.assertEqual(a[4]["receipt"],30)
        self.assertEqual(sum(x["scrap_chf"] for x in a),1800)

    def test_eight_weeks(self):
        e=fixed([0]*9,lags=[8]+[3]*8,long_lead=True)
        records=[e.step(a)[4] for a in [3,2]+[0]*7]
        self.assertEqual([x["receipt"] for x in records],[0]*8+[50])
        self.assertEqual(records[1]["lead"],7)

    def test_early_warnings(self):
        for mode in ("basis","eingang","druck","lieferzeit","stabil"):
            sc=scenarios(mode,[133])[0]
            for i in np.flatnonzero(sc.countdown==1):
                self.assertEqual(sc.countdown[i-3:i+1].tolist(),[4,3,2,1])
            if mode=="stabil":
                self.assertFalse(sc.countdown.any())

    def test_coupling(self):
        p=scenarios("basis",[720])[0]
        for mode in ("eingang","druck","stabil","lieferzeit","prognose"):
            s=scenarios(mode,[720])[0]
            np.testing.assert_array_equal(s.demand,p.demand)
            if mode!="prognose":
                np.testing.assert_array_equal(s.forecasts,p.forecasts)
            else:
                np.testing.assert_allclose(s.forecasts,p.forecasts*.8)

    def test_all_scenarios(self):
        for name in ("eingang","lieferzeit","basis","druck","prognose","stabil","abrufe"):
            pars=config(name)
            env=RocheInventoryEnv(pars)
            env.reset(options={"scenario":scenarios(name,[320])[0]})
            r=Forecast(.95,40)
            for i in range(pars.horizon):
                old=env.position
                obs,reward,term,end,d=env.step(r(env))
                self.assertTrue(env.observation_space.contains(obs))
                self.assertAlmostEqual(old+d["order"]-d["scrap"]-d["demand"],env.position)
                self.assertLessEqual(env.net,150.00000001)
                self.assertAlmostEqual(-reward*1000,d["total_chf"])
                self.assertEqual(end,i==BURN+51)

    def test_new_split(self):
        self.assertTrue(TRAIN_YEARS<min(VALID)<min(TEST)<=max(TEST)<min(NEW))
        self.assertEqual((len(NEW),len(set(SEEDS))),(500,3))

    @staticmethod
    def csv(date="2025-01-13"):
        return StringIO("artikel,montag,bedarf_stk,f0,f1,f2,f3,f4,wechsel\n"
                        "A,2025-01-06,100,100,200,,,,0\n"
                        f"A,{date},200,200,300,,,,1\n")

    def test_forecast_target(self):
        r=analyze(self.csv(),StringIO("artikel,bestellt,freigegeben\nA,2025-01-01,2025-01-29\n")).iloc[0]
        self.assertEqual((r.paare1,r.wape1_pct,r.mittel_wochen),(1,0.,4.))
        self.assertTrue(pd.isna(r.wape2_pct))

    def test_calendar_quality(self):
        for day in ("2025-01-20","2025-01-06","2025-01-14"):
            with self.assertRaises(ValueError):
                analyze(self.csv(day))

    def test_release_quality(self):
        with self.assertRaises(ValueError):
            analyze(self.csv(),StringIO("artikel,bestellt,freigegeben\nA,2025-03-04,2025-01-29\n"))


if __name__=="__main__":
    unittest.main()
