"""Daten der Abgabe, Vortragsfolien und Inhalt beider Downloadpakete prüfen."""
from pathlib import Path
from zipfile import ZipFile
import html
import json
import re
import pandas as pd

PROJECT = Path(__file__).resolve().parent
ROOT = PROJECT.parent
TALK = ROOT / 'vortrag'
DOCS = ROOT / 'dokumentation'


def check(condition, key):
    if not condition:
        raise ValueError(f'Abgabe weicht ab bei {key}')


def verify_bundle(file, base, mapping):
    with ZipFile(file) as z:
        check(z.testzip() is None, file)
        check(len(z.namelist()) == len(set(z.namelist())), 'Doppelte Archivpfade')
        for path in z.namelist():
            if path.endswith('/') or path.lower().endswith('start.txt'):
                continue
            target = mapping.get(path, base / path.removeprefix('Trainingspaket/'))
            check(z.read(path) == target.read_bytes(), path)
        check(set(mapping).issubset(z.namelist()), 'Pflichtdateien in ' + file.name)


def check_delivery():
    deck = (TALK/'Praesentation.html').read_text(encoding='utf-8')
    slides = deck.split('<section ')[1:]
    steps = [int(re.search(r'data-steps="(\d+)"', v)[1]) for v in slides]
    check(len(steps) == 26 and sum(steps[:16]) == 55 and steps[16:] == [1]*10, 'Navigation')
    check('meinem arbeitgeber' not in (TALK/'Sprechskript.md').read_text(encoding='utf8').lower(),
          'Öffentliche Fassung')
    control = pd.read_csv(PROJECT/'kontrolle/ergebnis.csv').set_index('plan')
    for key, slide in [('Material624', 13), ('Kosten624', 13), ('Regel95', 14),
                       ('OhnePPO', 14), ('PPO95', 14)]:
        r = control.loc[key]
        for v in (f'{r.cost:,.0f}', f'{r.scrap:,.0f}', f'{r.service:.2f} %'):
            check(v.replace(',', '’') in slides[slide], key + ' ' + v)
    sim = (PROJECT / 'Simulation.html').read_text(encoding='utf8')
    for filename in ['Lager.html', 'Bestellvorschlag.html']:
        view = (PROJECT/filename).read_text(encoding='utf8')
        check(html.escape(view, quote=True) in sim, filename + ' in Simulation')
    data = json.JSONDecoder().raw_decode(view.split('const dataset=', 1)[1])[0]
    expected = control.loc[['OhnePPO','PPO95','Regel95','Reserve']].reset_index()
    check(data['control'] == expected.round(6).to_dict('records'), 'Kontrolljahre in der Demo')
    delta = pd.read_csv(PROJECT/'kontrolle/differenzen.csv')
    ref = delta[(delta.plan=='PPO95') & (delta.reference!='Mittelwert') &
                delta.metric.isin(['cost','scrap','service'])]
    check(data['delta'] == ref.round(6).to_dict('records'), 'Intervalle in der Demo')
    files = {n: TALK/n for n in ('Praesentation.html','Sprechskript.docx','Sprechskript.pdf','Folien.pdf')}
    files.update({n: PROJECT/n for n in ('Bestellvorschlag.html','Lager.html')})
    files.update({'Dokumentation/'+p.name:p for p in DOCS.iterdir() if p.suffix in ('.pdf','.docx')})
    verify_bundle(TALK/'Klickpraesentation.zip', TALK, files)
    verify_bundle(DOCS/'Trainingspaket.zip', PROJECT, {
        'Trainingspaket/Trainingsnachweis.pdf': DOCS/'Trainingsnachweis.pdf',
        'Trainingspaket/kontrolltest.py': PROJECT/'kontrolltest.py',
        'Trainingspaket/kontrolle/Kosten624.zip': PROJECT/'kontrolle/Kosten624.zip'})
    print('Folien, Simulation, eingebettete Daten und beide ZIP-Pakete stimmen überein.')


if __name__ == '__main__':
    check_delivery()
