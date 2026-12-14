"""Prüfungen der veröffentlichten Vorlesungsbeispiele und der Mehrzielauswertung."""
import unittest

import numpy as np
import pandas as pd
import torch

from lernbeispiel import nachvollziehen, verify, vergleiche


class TestLernbeispiel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)
        cls.trace = nachvollziehen()
        cls.example = cls.trace.head(52).reset_index(drop=True)

    def test_replay(self):
        verify(self.trace)
        published = pd.read_csv("vergleich/lernbeispiel.csv")
        pd.testing.assert_frame_equal(published, self.example, rtol=1e-4, atol=2e-5)

    def test_forecast_alignment(self):
        example = self.example
        self.assertEqual(round(1000 * example.f4.iloc[0]), 20374)
        self.assertEqual(round(1000 * example.demand.iloc[4]), 12787)
        self.assertEqual(example.lead.iloc[0], 4)
        self.assertEqual(round(1000 * (example.f4.iloc[0] - example.demand.iloc[4])), 7587)

    def test_actor_critic(self):
        a = self.example.iloc[0]
        self.assertAlmostEqual(a.p60, .984211, places=4)
        self.assertEqual(a.order, 60)
        self.assertAlmostEqual(a.cost, 800 + 15 * (a.net - a.demand))
        self.assertAlmostEqual(a.r, -a.cost / 1000)
        self.assertAlmostEqual(a.r_train, a.r / 10)
        self.assertAlmostEqual(a.td, .06992, places=4)
        self.assertLess(self.example.iloc[3].td, 0)

    def test_tradeoffs(self):
        data = vergleiche()
        pd.testing.assert_frame_equal(pd.read_csv("vergleich/kosten_und_ausschuss.csv"), data)
        q = data.query("policy == 'PPO_742' and reference == 'SAP'").set_index("metric")
        self.assertLess(q.loc["total_chf", "hi"], 0)
        self.assertGreater(q.loc["scrap_units", "lo"], 0)
        prior = pd.read_csv("vergleich/differenzen.csv")
        for k in ["PPO_742", "A2C_742", "Service"]:
            old = prior.query("policy == @k and metric == 'scrap_chf'")
            new = data.query("policy == @k and reference == 'Forecast' and metric == 'scrap_units'")
            fields = ["delta", "lo", "hi"]
            np.testing.assert_allclose(old[fields], new[fields]*60)


if __name__ == "__main__":
    unittest.main()
