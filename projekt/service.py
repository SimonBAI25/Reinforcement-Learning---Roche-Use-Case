"""Zusatzexperiment, Auswahl einer Prognoseregel unter einer illustrativen Servicevorgabe."""
import pandas as pd
import numpy as np
from statistics import NormalDist
from review import OUT,run,totals,summarize,scenarios,Forecast,VALID,NEW
from inventory import Config,RocheInventoryEnv


def search():
    env=RocheInventoryEnv(Config(on_receipt=True))
    rows=[]
    for target in [.95,.975,.99,.995,.999,.9999]:
        for gap in [0,10,20,30,40,50]:
            rule=Forecast(target,gap)
            years=[]
            for seed in VALID:
                env.reset(seed=seed)
                logs=[env.step(rule(env))[4] for _ in range(52)]
                years.append([env.cost,100*np.mean([x["otif"] for x in logs if x["otif"] is not None])])
            means=np.mean(years,axis=0)
            rows.append(dict(service=target,gap=gap,valid_chf=means[0],valid_otif=means[1]))
    return pd.DataFrame(rows)


if __name__=="__main__":
    OUT.mkdir(exist_ok=True)
    val=search()
    val.to_csv(OUT/"service_valid.csv",index=False)
    eligible=val.loc[val.valid_otif>=95].sort_values("valid_chf")
    selected=(eligible if len(eligible)>0 else val.sort_values("valid_otif",ascending=False)).iloc[0]
    print("Regeln über Schwelle",len(eligible),selected)
    rule=Forecast(float(selected.service),int(selected.gap))
    logs=run("Service",rule,"eingang",scenarios("eingang"))
    y=totals(logs)
    y.to_csv(OUT/"service_jahre.csv",index=False)
    logs[logs.seed<NEW.start+100].to_csv(OUT/"service_wochen.csv.gz",index=False,compression={"method":"gzip","mtime":0})
    stats=summarize(y)
    stats["p95_chf"]=y.total_chf.quantile(.95)
    stats["parameter"]=selected.service
    stats["gap"]=selected.gap
    stats["valid_otif"]=selected.valid_otif
    stats["eligible"]=len(eligible)
    stats.to_csv(OUT/"service_kpi.csv")
    print(stats.T)
