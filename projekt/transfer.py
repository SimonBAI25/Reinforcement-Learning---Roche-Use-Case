"""Wirkung der Lagergrenze bei identischen, unverändert übernommenen Regeln."""
import json
import pandas as pd
import torch
from review import OUT, run, scenarios, totals, summarize, load, SAP, Forecast
from pathlib import Path


if __name__=="__main__":
    torch.set_num_threads(1)
    OUT.mkdir(exist_ok=True)
    settings=json.loads(Path("results/selection.json").read_text())
    rules={"SAP":SAP(**settings["SAP"]),"Forecast":Forecast(**settings["Forecast"]),
           "PPO":load(settings["PPO"]["name"])}
    paths=scenarios("eingang")
    data=pd.concat([totals(run(k,v,"eingang",paths)) for k,v in rules.items()])
    data.to_csv(OUT/"transfer_jahre.csv",index=False)
    summary=summarize(data)
    print(summary[["total_chf","otif_pct","fill_pct","mean_inventory","deferred_weeks","backlog_weeks"]])
    summary.to_csv(OUT/"transfer_kpi.csv")
