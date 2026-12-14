"""Regression der Druckwechsel-Logik und der unabhängigen Serviceauswahl."""
import unittest
from test_inventory import fixed
from baselines import Forecast
from train import TEST,VALID,TRAIN_YEARS
from review import NEW,BURN,run,scenarios,totals
from servicecheck import CAL,FINAL,measure,select,GRID,Z
import pandas as pd


class ServiceCheckTests(unittest.TestCase):
    def test_written_off_receipt_does_not_delay_order(self):
        e=fixed([0]*5,0,(0,0,0,20,0),lags=[3]*5,times=[4,3,2,1,0,0],fixed_version=True)
        steps=[e.step(a)[4] for a in [3,0,0,0,0]]
        self.assertEqual(steps[0]["obsolete_incoming"],20.)
        self.assertEqual(steps[0]["lead"],3)
        self.assertEqual(steps[3]["receipt"],30.)
        self.assertEqual(steps[3]["scrap"],30.)
        self.assertEqual(steps[4]["receipt"],0.)
        self.assertEqual(sum(x["scrap_chf"] for x in steps),3000.)

    def test_still_open_receipt_prevents_overtaking(self):
        e=fixed([0]*5,0,(0,0,0,20,0),lags=[3]*5,times=[4,3,2,1,0,0])
        steps=[e.step(a)[4] for a in [3,0,0,0,0]]
        self.assertEqual(steps[0]["lead"],4)
        self.assertEqual(steps[4]["receipt"],50.)
        self.assertEqual(sum(x["scrap_chf"] for x in steps),0.)

    def test_disjoint_seeds(self):
        self.assertTrue(TRAIN_YEARS<min(VALID)<min(TEST)<min(NEW)<=max(NEW)<min(CAL)<=max(CAL)<min(FINAL))
        self.assertEqual((BURN,len(CAL),len(FINAL),len(GRID)),(12,250,500,36))
        self.assertTrue(2.98<Z<3.01)

    def test_identical_measurement_window(self):
        seeds=[4400011,4400055,4400123]
        paths=scenarios("eingang",seeds)
        rule=Forecast(.975,40)
        regular=totals(run("test",rule,"eingang",paths,seeds)).set_index("seed")
        for s,p in zip(seeds,paths):
            cost,otif=measure(rule,p,s)
            self.assertAlmostEqual(regular.loc[s,"total_chf"],cost)
            self.assertAlmostEqual(regular.loc[s,"otif_pct"],otif)

    def test_threshold_and_infeasibility(self):
        t=pd.DataFrame([[.95,20,60000,95.1,94.5],[.99,30,61000,96.5,95.1]],
            columns=["service","gap","total_chf","otif_pct","lower_pct"])
        best=select(t)
        self.assertEqual(best["Mittelwert"]["gap"],20)
        self.assertEqual(best["Mit_Puffer"]["gap"],30)
        with self.assertRaises(ValueError):
            select(t.head(1))

if __name__=="__main__":
    unittest.main()
