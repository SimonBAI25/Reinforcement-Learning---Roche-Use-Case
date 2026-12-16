"""Offline-Animation aus dem Datensatz des Nachtests erzeugen."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def read(f):
    return (HERE/f).read_text(encoding='utf-8')


def elements():
    data = json.loads((ROOT/'fortsetzung/lager.json').read_text())
    logic = 'const lagerData='+json.dumps(data,separators=(',',':'))+';\n'+read('halle.js')+'\n'+read('ablauf.js')
    return {'__CSS__':read('stil.css'), '__SCENE__':read('ansicht.html'), '__LOGIC__':logic}


def build():
    html = read('seite.html')
    for tag, value in elements().items():
        html = html.replace(tag, value)
    (ROOT/'Lager.html').write_text(html, encoding='utf-8')
    return html


if __name__ == '__main__':
    build()
