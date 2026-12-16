"""Prüft Lernstände, Optimierer und Protokolle. Optional neu ab zufälligem Netz trainieren."""
import argparse
import hashlib
import json
import platform
from pathlib import Path

import gymnasium
import numpy as np
import pandas as pd
import stable_baselines3
import torch
from stable_baselines3 import PPO
from trainingsdemo import RUN, repeat
from train import N_ENVS, ROLLOUT, HORIZON
from weiterlernen import (ROOT, BASE, OUTPUT, START, END, INTERVAL, PENALTIES,
                           TRAIN_START, choose, train_more)

ARCHIVE = ROOT / 'trainingsstaende'


def require(cond, message):
    if not cond:
        raise ValueError(message)


def digest(path):
    """Vergleiche gelernte Tensoren unabhängig vom Zeitstempel im ZIP."""
    model = PPO.load(path, device='cpu')
    h = hashlib.sha256()
    flat = []
    for key, v in sorted(model.policy.state_dict().items()):
        a = v.detach().cpu().numpy()
        require(np.isfinite(a).all(), f'Ungültige Gewichte in {path}')
        h.update(f'{key}/{a.shape}/{a.dtype}/'.encode())
        h.update(a.tobytes(order='C'))
        flat.append(a.ravel())
    state = model.policy.optimizer.state
    steps = {int(x['step'].item()) for x in state.values()} or {0}
    n = model.num_timesteps
    expected = n // (N_ENVS * ROLLOUT) * 5 * 5
    require(steps == {expected} and (not n or len(state) == len(flat)), f'Adam in {path}')
    return dict(wochen=n, adam=expected, sha256=h.hexdigest()), np.concatenate(flat)


def fingerprints(folder):
    return {f'{q}/{n}': digest(folder/f'lauf_{q}/ppo_{n}.zip')[0] for q in PENALTIES
            for n in range(START + INTERVAL, END + 1, INTERVAL)}


def compare(frame, ref):
    pd.testing.assert_frame_equal(frame.reset_index(drop=True), ref.reset_index(drop=True),
                                  rtol=1e-11, atol=1e-8, check_dtype=False)


def check(replay=None):
    torch.set_num_threads(1)
    print('Python',platform.python_version(),'| PyTorch',torch.__version__,'| Gymnasium',
          gymnasium.__version__,'| Stable-Baselines3',stable_baselines3.__version__)
    scores = pd.read_csv(OUTPUT/'validierung.csv')
    logs = pd.read_csv(OUTPUT/'training.csv.gz')
    selected = json.loads((OUTPUT/'auswahl.json').read_text())
    manifest = json.loads((OUTPUT/'gewichte.json').read_text())
    require(len(manifest)==33 and len(logs)==33000 and len(scores)==36, 'Umfang der Daten')
    require(choose(scores)==selected, 'Modellauswahl')
    for q in PENALTIES:
        g = logs[logs.penalty==q]
        v = scores[scores.penalty==q]
        np.testing.assert_array_equal(v.steps, np.arange(START, END+1, INTERVAL))
        np.testing.assert_array_equal(g.seed, np.arange(TRAIN_START, TRAIN_START+11000))
        np.testing.assert_array_equal(g.steps, START+(1+np.arange(11000)//N_ENVS)*N_ENVS*HORIZON)
        np.testing.assert_allclose(-g.reward_train*10000, g.chf+q*g.scrap_pcs/1000, atol=1e-7)
        if replay:
            compare(pd.read_csv(replay/f'lauf_{q}/train.csv'), g.drop(columns='penalty'))
            compare(pd.read_csv(replay/f'lauf_{q}/valid.csv'), v)
    initial, x0 = digest(ARCHIVE/'stand_000000.zip')
    base, xb = digest(BASE)
    require(initial['wochen']==0 and base['wochen']==START and
            digest(ARCHIVE/f'stand_{START}.zip')[0]==base,'Ausgangsmodell')
    print('Modell | Wochen | Adam-Schritte | veränderte Parameter gegenüber Bezug | SHA-256')
    print('Start',0,0,'–',initial['sha256'])
    for name, data, x, ref in [('Basis',base,xb,x0)]+[
            (key,*digest(OUTPUT/f'{key}.zip'),xb) for key in selected]:
        if name in selected:
            pick = selected[name]
            require(data==manifest[f"{pick['penalty']}/{pick['steps']}"], name)
        changed = np.count_nonzero(x != ref)
        require(changed>0, name)
        print(name,data['wochen'],data['adam'],f'{changed}/{len(x)}',data['sha256'])
    print('33’000 Episoden, Belohnungsformel und Auswahl aus 33 zusätzlichen Ständen geprüft.')
    if replay:
        for suffix in ('train','valid'):
            f = f'results/{RUN}_{suffix}.csv'
            compare(pd.read_csv(replay/f),pd.read_csv(ROOT/f))
        for f in ARCHIVE.glob('stand_*.zip'):
            require(digest(f)[0]==digest(replay/'models'/f.name)[0], f.name)
        require(digest(replay/f'models/{RUN}.zip')[0]==base,'Neutraining der Basis')
        require(fingerprints(replay)==manifest, 'Abweichung im erneuten Weitertraining')
        print('Neutraining ab Initialisierung bestätigt. Alle 14 Ausgangsstände und 33 Folgestände')
        print('sind bei allen Netzgewichten bitgleich. Trainings- und Validierungsprotokolle stimmen')
        print('innerhalb der numerischen Toleranz überein. Dies ist eine Replikation mit gleichen Seeds.')


def short_experiment():
    """Ersten Rollout auf der CPU wiederholen. Keine Abgabedatei verändern."""
    import tempfile
    import train
    from trainingsdemo import Snapshots
    previous = train.TRAIN_YEARS
    try:
        # 20 Umgebungen mal 104 Wochen entsprechen 40 Jahren.
        train.TRAIN_YEARS = N_ENVS * ROLLOUT // HORIZON
        with tempfile.TemporaryDirectory() as work:
            train.train('B', seed=742, receipt=True, output=Path(work), tracker=Snapshots)
            for step in (0, N_ENVS*ROLLOUT):
                file = f'stand_{step:06d}.zip'
                actual, _ = digest(Path(work)/'models'/file)
                require(actual == digest(ARCHIVE/file)[0], 'Abweichung bei '+file)
                print(f"{step} Wochen, {actual['adam']} Adam-Schritte. Alle Gewichte bitgleich mit {file}.")
    finally:
        train.TRAIN_YEARS = previous


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--kurz',action='store_true',help='Erste 2’080 Trainingswochen neu berechnen')
    mode.add_argument('--neu',type=Path,help='Frischer Zielordner für komplettes Neutraining')
    mode.add_argument('--lauf',type=Path,help='Vorhandene vollständige Replikation prüfen')
    args = parser.parse_args()
    if args.neu:
        repeat(args.neu)
        for q in PENALTIES:
            train_more(args.neu, q, args.neu/f'models/{RUN}.zip')
    check(args.neu or args.lauf)
    if args.kurz:
        short_experiment()
