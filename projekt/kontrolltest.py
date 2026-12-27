"""Zusätzlicher Test für zwei feste Trainingsstände und die Anpassung der Bestellgrenze."""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from stable_baselines3 import PPO

from baselines import Forecast
from review import scenarios
from testlauf95 import simulate
from trainingsnachweis import digest, require

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'kontrolle'
SEEDS = range(11_000_000, 11_002_000)
METRICS = ['cost', 'order_chf', 'holding', 'backlog_chf', 'scrap_chf',
           'scrap', 'service', 'orders', 'year95']
PAIRS = [('Material624', 'Kosten624'), ('PPO95', 'OhnePPO'),
         ('PPO95', 'Regel95'), ('PPO95', 'Reserve')]


def plans():
    """Keine Auswahl auf den Kontrolljahren. Die Prüfsummen stammen aus der Erststudie."""
    models = {}
    for label, folder, key, path in [
        ('Material624', 'fortsetzung', '600/624000', 'fortsetzung/Material.zip'),
        ('Kosten624', 'fortsetzung', '0/624000', 'kontrolle/Kosten624.zip'),
        ('PPO95', 'ziel95', '2026_416000', 'ziel95/PPO95.zip'),
    ]:
        ref = json.loads((ROOT / folder / 'gewichte.json').read_text())[key]
        require(digest(ROOT / path)[0] == ref, 'Abweichender Modellstand ' + label)
        models[label] = PPO.load(ROOT / path, device='cpu')
    models.update(OhnePPO=Forecast(.985, 40), Regel95=Forecast(.985, 30),
                  Reserve=Forecast(.99, 40))
    return models


def simulate_years():
    paths = scenarios('eingang', SEEDS)
    frames = []
    for name, model in plans().items():
        result, _ = simulate(model, SEEDS, paths, hybrid=name == 'PPO95',
                             collect=True, components=True)
        frames.append(result[['seed', *METRICS, 'positive', 'full', 'changes']].assign(plan=name))
        print(name, 'geprüft', flush=True)
    return pd.concat(frames, ignore_index=True)


def summarize(data):
    expected = {name for pair in PAIRS for name in pair}
    require(set(data.plan) == expected, 'Verfahren fehlen')
    require(not data.duplicated(['plan', 'seed']).any(), 'Doppeltes Jahr')
    require(data.groupby('seed')[['changes', 'positive']].nunique().eq(1).all().all(),
            'Abweichende Anzahl Druckwechsel oder Bedarfswochen')
    require(data.positive.between(1, 52).all() and data.full.between(0, data.positive).all(),
            'Ungültige Bedarfswochen')
    np.testing.assert_allclose(data.cost, data[METRICS[1:5]].sum(axis=1), rtol=1e-10)
    np.testing.assert_allclose(data.scrap_chf, data.scrap * .06)
    np.testing.assert_allclose(data.order_chf, data.orders * 800)
    np.testing.assert_allclose(data.service, 100 * data.full / data.positive)
    np.testing.assert_array_equal(data.year95, 100 * (data.service >= 95))
    frames = {}
    for name, rows in data.groupby('plan', sort=False):
        block = rows.set_index('seed').sort_index()
        np.testing.assert_array_equal(block.index, list(SEEDS))
        frames[name] = block[METRICS].to_numpy()
    summary = data.groupby('plan', sort=False)[METRICS].mean().reset_index()
    summary['years_at_target'] = (summary.year95 * len(SEEDS) / 100).round().astype(int)
    return summary, frames


def paired(frames, repeats=10_000):
    """Je Ziehung dieselben ganzen Jahre für alle Verfahren. Speicher in Blöcken begrenzt."""
    rng = np.random.default_rng(51095)
    size = len(SEEDS)
    # Letzte Spalten für die Darstellung der mittleren Lieferfähigkeit in der Präsentation.
    service = [matrix[:, METRICS.index('service')] for matrix in frames.values()]
    values = np.column_stack([frames[a] - frames[b] for a, b in PAIRS] + service)
    means = values.mean(axis=0)
    samples = np.empty((repeats, len(means)))
    for start in range(0, repeats, 250):
        block = samples[start:start+250]
        ix = rng.integers(0, size, size=(len(block), size))
        weights = np.array([np.bincount(row, minlength=size) for row in ix])
        block[:] = (weights / size) @ values
    lo, hi = np.quantile(samples, [.025, .975], axis=0)
    labels = [(a, b, m) for a, b in PAIRS for m in METRICS]
    labels.extend((name, 'Mittelwert', 'service') for name in frames)
    return pd.DataFrame(labels, columns=['plan', 'reference', 'metric']).assign(
        delta=means, lo=lo, hi=hi)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', type=Path, help='Ergebnisse in neuem Ordner speichern')
    args = parser.parse_args()
    torch.set_num_threads(1)
    years = simulate_years()
    result, frames = summarize(years)
    diffs = paired(frames)
    print(result.round(3).to_string(index=False))
    print(diffs.round(3).to_string(index=False))
    if args.export:
        args.export.mkdir(exist_ok=False, parents=True)
    for file, df in [('jahre.csv.gz', years), ('ergebnis.csv', result), ('differenzen.csv', diffs)]:
        if args.export:
            comp = dict(method='gzip', mtime=0) if file.endswith('.gz') else None
            df.to_csv(args.export / file, index=False, compression=comp)
        else:
            pd.testing.assert_frame_equal(df, pd.read_csv(OUT / file),
                                          check_dtype=False, rtol=1e-9, atol=1e-7)
    print('6 Verfahren, 2’000 gemeinsame Jahrespfade, 624’000 Messwochen, 4 Vergleiche.')


if __name__ == '__main__':
    main()
