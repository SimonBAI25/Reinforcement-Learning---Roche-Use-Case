"""Lokale Plausibilitätsprüfung je Packmittel. Keine Verbindung zu externen Diensten."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

FIELDS = ["artikel","montag","bedarf_stk","f0","f1","f2","f3","f4","wechsel"]
LEADS = ["artikel","bestellt","freigegeben"]


def article(d):
    # Auch im Lieferprotokoll dieselbe Kennung verwenden. Doppelzeilen danach erkennen.
    d["artikel"] = d.artikel.str.strip()
    if d.artikel.isna().any() or d.artikel.eq("").any():
        raise ValueError("Anonymisierte Artikelkennung fehlt")


def analyze(weekly, deliveries=None):
    d=pd.read_csv(weekly,dtype={"artikel":str},usecols=FIELDS)
    if len(d)==0:
        raise ValueError("Keine Wochen vorhanden")
    article(d)
    d.montag=pd.to_datetime(d.montag,format="%Y-%m-%d",errors="raise")
    if d.montag.isna().any() or (d.montag.dt.weekday!=0).any():
        raise ValueError("Jede Zeile braucht den Montag der Woche")
    if d.duplicated(["artikel","montag"]).any():
        raise ValueError("Mehrere Einträge für denselben Artikel und Montag")
    d=d.sort_values(["artikel","montag"])
    if (d.groupby("artikel").montag.diff().dropna()!=pd.Timedelta(days=7)).any():
        raise ValueError("Fehlende Wochen. Nur bestätigte Nullbedarfe als 0 erfassen")
    for k in FIELDS[2:]:
        d[k]=pd.to_numeric(d[k],errors="raise")
        if (d[k]<0).any() or np.isinf(d[k]).any():
            raise ValueError(f"Unzulässige Mengen in {k}")
    if d.bedarf_stk.isna().any() or not d.wechsel.isin([0,1]).all():
        raise ValueError("Bedarf und Wechsel (0 oder 1) sind Pflichtfelder")
    rows=[]
    for ident,g in d.groupby("artikel"):
        y=g.bedarf_stk
        row=dict(artikel=ident,wochen=len(g),mittel_stk=y.mean(),null_pct=100*y.eq(0).mean(),
                 cv=y.std()/y.mean() if y.mean() else np.nan,
                 wechsel_pro_52=52*g.wechsel.mean(),wechsel_gemeldet=g.wechsel.sum())
        for h in range(5):
            # Immer Stand t mit tatsächlichem Ziel t+h vergleichen, nie mit dem Stand t+h.
            z=y.shift(-h)
            f=g[f"f{h}"]
            valid=z.notna()&f.notna()
            den=z[valid].sum()
            row[f"paare{h}"]=int(valid.sum())
            row[f"wape{h}_pct"]=100*(f[valid]-z[valid]).abs().sum()/den if den>0 else np.nan
            row[f"bias{h}_pct"]=100*(f[valid]-z[valid]).sum()/den if den>0 else np.nan
        rows.append(row)
    stats=pd.DataFrame(rows)
    if deliveries is not None:
        b=pd.read_csv(deliveries,dtype={"artikel":str},usecols=LEADS)
        article(b)
        if not set(b.artikel)<=set(d.artikel):
            raise ValueError("Bestellungen ohne zugehörige Wochenserie")
        for k in LEADS[1:]:
            b[k]=pd.to_datetime(b[k],format="%Y-%m-%d",errors="raise")
        b["wochen"]=(b.freigegeben-b.bestellt).dt.days/7
        if b.wochen.isna().any() or (b.wochen<0).any():
            raise ValueError("Bestelldatum und Freigabe prüfen")
        stats=stats.merge(b.groupby("artikel").wochen.agg(lieferungen="size",mittel_wochen="mean",
                          p95_wochen=lambda x:x.quantile(.95)),on="artikel",how="left")
    return stats


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("wochen",type=Path)
    p.add_argument("--lieferungen",type=Path)
    a=p.parse_args()
    print(analyze(a.wochen,a.lieferungen).to_string(index=False))
