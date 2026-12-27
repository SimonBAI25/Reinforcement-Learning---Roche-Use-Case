"""Offline-Sicht für die Disposition. Keine Schnittstelle zu einem Planungssystem."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parent


def build():
    folder=ROOT/'ziel95'
    demo=pd.read_csv(folder/'demo.csv').sort_values(['year','week'])
    stats=pd.read_csv(folder/'ergebnis.csv')
    ci=pd.read_csv(folder/'intervalle.csv')
    ci=ci[(ci.type=='Wert') & (ci.metric=='service')].set_index('plan')
    stats=stats.join(ci[['lo','hi']],on='plan')
    assert len(demo)==520 and len(stats)==7
    control = pd.read_csv(ROOT/'kontrolle'/'ergebnis.csv')
    control = control.set_index('plan').loc[['OhnePPO','PPO95','Regel95','Reserve']].reset_index()
    delta = pd.read_csv(ROOT/'kontrolle'/'differenzen.csv')
    delta = delta[(delta.plan=='PPO95') & (delta.reference!='Mittelwert') &
                  delta.metric.isin(['cost','scrap','service'])]
    serial=dict(control=control.round(6).to_dict('records'),
                delta=delta.round(6).to_dict('records'),cols=list(demo),rows=demo.round(6).values.tolist(),results=stats.round(6).to_dict('records'))
    data=json.dumps(serial,separators=(',',':'),allow_nan=False)
    code=(ROOT/'lager/halle.js').read_text(encoding='utf8')
    text=(ROOT/'vorschlag.template.html').read_text(encoding='utf8')
    text=text.replace('__DATA95__',data).replace('__SCENE95__',code)
    (ROOT/'Bestellvorschlag.html').write_text(text,encoding='utf8')
    return text


if __name__=='__main__':
    build()
