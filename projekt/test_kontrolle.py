"""Prüfungen der neuen Kostenzerlegung, Paarbildung und lokalen Dateneingabe."""
from io import StringIO
import unittest

import numpy as np
import pandas as pd

from baselines import Forecast
from datencheck import analyze
from hybrid95 import TEST
from kontrolltest import METRICS, OUT, SEEDS, paired, summarize
from review import scenarios
from testlauf95 import simulate


class ControlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.y = pd.read_csv(OUT / 'jahre.csv.gz')

    def test_same_paths_new_years(self):
        self.assertGreaterEqual(SEEDS.start, TEST.stop)
        table, _ = summarize(self.y)
        self.assertEqual((len(table), len(SEEDS)), (6, 2000))
        self.assertEqual(len(self.y), 12000)

    def test_reject_broken_pair(self):
        for mod in (self.y.iloc[1:], pd.concat([self.y, self.y.iloc[:1]])):
            with self.assertRaises((ValueError, AssertionError)):
                summarize(mod)

    def test_denominator_is_weeks_with_demand(self):
        changed = self.y.copy()
        changed.loc[0, 'service'] = 100 * changed.loc[0, 'full'] / 52 + 0.017
        with self.assertRaises(AssertionError):
            summarize(changed)

    def test_constant_effect_in_bootstrap(self):
        _, data = summarize(self.y.sample(frac=1, random_state=13))
        data['PPO95'] = data['OhnePPO'].copy()
        data['PPO95'][:, METRICS.index('cost')] += 123
        out = paired(data, repeats=30)
        r = out.query("reference == 'OhnePPO' and metric == 'cost'")
        np.testing.assert_allclose(r[['delta', 'lo', 'hi']], [[123] * 3])

    def test_replay_cost_components(self):
        seeds = SEEDS[:3]
        year, _ = simulate(Forecast(.985, 30), seeds, scenarios('eingang', seeds),
                           collect=True, components=True)
        saved = self.y[self.y.plan.eq('Regel95')].set_index('seed')
        np.testing.assert_allclose(year[METRICS], saved.loc[list(seeds), METRICS])

    def test_key_normalization(self):
        weekly = 'artikel,montag,bedarf_stk,f0,f1,f2,f3,f4,wechsel\n A ,2026-01-05,2,1,1,1,1,1,0\n'
        deliveries = 'artikel,bestellt,freigegeben\nA,2026-01-01,2026-01-22\n'
        row = analyze(StringIO(weekly), StringIO(deliveries)).iloc[0]
        self.assertEqual((row.artikel, row.mittel_wochen), ('A', 3))
        with self.assertRaisesRegex(ValueError, "Mehrere Einträge"):
            analyze(StringIO(weekly + 'A,2026-01-05,2,1,1,1,1,1,0\n'))


if __name__ == '__main__':
    unittest.main()
