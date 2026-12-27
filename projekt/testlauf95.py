"""Auswahl auf 500 Kalibrierjahren und gesonderter Test des 95-%-Ziels."""
import argparse
import json
from pathlib import Path
import shutil
from statistics import NormalDist
from tempfile import TemporaryDirectory
import numpy as np
import pandas as pd
import torch
from stable_baselines3 import PPO
from baselines import Forecast
from inventory import RocheInventoryEnv
from review import BURN, config, scenarios
from hybrid95 import (OUT, ROOT, GRID, TARGET, CAL, TEST, STEPS, INTERVAL, SEEDS, P, GAP,
                      OFFSETS, encode, volume, score, train, TRAIN, N, ROLL, INTERNAL)
from trainingsnachweis import digest

K = len(GRID)+len(SEEDS)*STEPS//INTERVAL
Z = NormalDist().inv_cdf(1-.05/K)
METRICS = ['cost','holding','scrap','service','stock','orders','fill','year95','score']
PARAMS = [f'{i}_{j}' for i,j in GRID]
BASE = ROOT/'fortsetzung'


def simulate(plan, seeds, paths, hybrid=False, collect=False, *, components=False):
    """Gleiche exogene Szenarien und Preise für alle. OTIF ist eine Quote je Jahr."""
    envs = [RocheInventoryEnv(config('eingang')) for _ in seeds]
    obs = [e.reset(seed=s,options={'scenario':p})[0] for e,s,p in zip(envs,seeds,paths)]
    a = np.zeros((len(seeds),10))
    example = []
    if components:
        fees = np.zeros((len(seeds), 3))
    for t in range(BURN+52):
        if hybrid:
            codes, points = zip(*(encode(e,x) for e,x in zip(envs,obs)))
            ids = plan.predict(np.stack(codes),deterministic=True)[0]
            orders = [volume(e.position,r,OFFSETS[int(k)]) for e,r,k in zip(envs,points,ids)]
        elif isinstance(plan,PPO):
            orders = plan.predict(np.stack(obs),deterministic=True)[0]
        else:
            orders = [plan(e) for e in envs]
        for j,(e,o) in enumerate(zip(envs,orders)):
            obs[j],_,_,end,d = e.step(int(o))
            if t<BURN:
                continue
            if collect:
                assert end == (t==BURN+51)
                assert d['demand']==paths[j].demand[t] and d['countdown']==paths[j].countdown[t]
                assert abs(d['total_chf']-(800*(o>0)+15*(d['inventory']+d['deferred'])+
                           250*d['backlog']+60*d['scrap'])) < 1e-6
                assert abs(e.position-(d['position']+d['order']-d['demand']-d['scrap'])) < 1e-6
            if components:
                fees[j] += (d['order_chf'], d['backlog_chf'], d['scrap_chf'])
            oif = d['otif']
            a[j] += (d['total_chf'],d['holding_chf'],d['scrap']*1000,oif==1,
                     oif is not None,d['inventory']*1000,o>0,d['on_time'],d['demand'],d['change'])
            if hybrid and collect and j < 10:
                # Forecast vier Wochen vor Bedarf. Nur bereits abgeschlossene Wochen für die KPIs.
                path = paths[j]
                old = path.forecasts[:t-4,4]
                actual = path.demand[4:t]
                assert len(old)==len(actual)
                hist = actual.sum()
                example.append(dict(year=j+1,week=t-BURN+1,net=d['net_start'],pipeline=d['position']-d['net_start'],
                    forecast=d['f4'],notice=d['countdown'],point=points[j],position=d['position'],
                    adjustment=OFFSETS[int(ids[j])],neutral=volume(d['position'],points[j],0)*10,
                    order=d['order'],actual=d['demand'],scrap=d['scrap'],missing=d['backlog'],
                    wape=100*np.abs(old-actual).sum()/hist if hist else None,
                    bias=100*(old-actual).sum()/hist if hist else None,n=len(actual)))
    cost,hold,scrap,full,n,stock,orders,served,demand,changes=a.T
    assert (n>0).all()
    service=100*full/n
    y = pd.DataFrame(dict(seed=seeds,cost=cost,holding=hold,scrap=scrap,service=service,
                   stock=stock/52,orders=orders,fill=100*served/demand,year95=100*(service>=TARGET),
                   score=score(cost,hold,scrap/1000),changes=changes,positive=n,full=full))
    if components:
        y['order_chf'], y['backlog_chf'], y['scrap_chf'] = fees.T
        np.testing.assert_allclose(fees.sum(axis=1) + hold, cost, rtol=1e-10)
    return y,pd.DataFrame(example)


def assess(family,tag,rule,paths):
    data,_ = simulate(rule,CAL,paths,family=='PPO')
    avg = data[METRICS].mean().to_dict()
    se = data.service.std(ddof=1)/np.sqrt(len(data))
    return dict(family=family,tag=tag,**avg,se=se,lower=avg['service']-Z*se)


def pick(table,family):
    pool = table[(table.family==family)&(table.lower>=TARGET)]
    if not len(pool):
        raise ValueError('Kein Kandidat mit ausreichender Lieferfähigkeit für '+family)
    return pool.sort_values(['score','cost','tag']).iloc[0].tag


def verify_logs(logs):
    assert len(logs)==len(SEEDS)*STEPS//52
    for seed in SEEDS:
        a=logs[logs.seed==seed]
        np.testing.assert_array_equal(a.year,TRAIN+np.arange(STEPS//52))
        np.testing.assert_array_equal(a.steps,(np.arange(STEPS//52)//N+1)*52*N)
        np.testing.assert_allclose(-10000*a['return'],score(a.cost,a.holding,a.scrap_k)+a.weight*a.missed)
        weight=4000.
        for i in range(0,len(a),N*ROLL//52):
            block=a.iloc[i:i+N*ROLL//52]
            np.testing.assert_allclose(block.weight,weight,atol=1e-7)
            weight=np.clip(weight+160*(INTERNAL-(100*(1-block.missed/block.positive)).mean()),0,12000)


def calibrate(src,out):
    out.mkdir(exist_ok=False,parents=True)
    paths=scenarios('eingang',CAL)
    rows=[]
    logs=[]
    states={}
    for seed in SEEDS:
        root=src/f'ppo_{seed}'
        logs.append(pd.read_csv(root/'jahre.csv').assign(seed=seed))
        for step in range(0,STEPS+1,INTERVAL):
            path=root/f'stand_{step}.zip'
            tag=f'{seed}_{step}'
            states[tag]=digest(path)[0]
            assert states[tag]['wochen']==step
            if not step:
                continue
            row=assess('PPO',tag,PPO.load(path,device='cpu'),paths)
            rows.append(row)
            print(tag,round(row['service'],2),round(row['lower'],2),round(row['score']),flush=True)
    logs=pd.concat(logs,ignore_index=True)
    verify_logs(logs)
    logs.to_csv(out/'training.csv.gz',index=False,compression=dict(method='gzip',mtime=0))
    for p,g in GRID:
        rows.append(assess('Regel',f'{p}_{g}',Forecast(p,g),paths))
    table=pd.DataFrame(rows)
    assert len(table)==K
    table.to_csv(out/'validierung.csv',index=False)
    (out/'gewichte.json').write_text(json.dumps(states,indent=2)+'\n')
    selection={f:pick(table,f) for f in ('PPO','Regel')}
    (out/'auswahl.json').write_text(json.dumps(selection,indent=2)+'\n')
    seed,step=selection['PPO'].split('_')
    shutil.copyfile(src/f'ppo_{seed}/stand_{step}.zip',out/'PPO95.zip')
    print('Auswahl eingefroren',selection,flush=True)


def compare(y):
    v=y[y.plan=='PPO95'].set_index('seed')[METRICS]
    rng=np.random.default_rng(9542)
    w=rng.multinomial(len(TEST),np.ones(len(TEST))/len(TEST),size=10000)/len(TEST)
    rows=[]
    for name,g in y.groupby('plan',sort=False):
        a=g.set_index('seed')[METRICS]
        assert v.index.equals(a.index)
        for kind,df in [('Wert',a),('PPO95 minus Vergleich',v-a)]:
            if kind!='Wert' and name=='PPO95':
                continue
            lo,hi=np.quantile(w@df.to_numpy(),[.025,.975],axis=0)
            for key,mean,l,h in zip(METRICS,df.mean(),lo,hi):
                rows.append([kind,name,key,mean,l,h])
    return pd.DataFrame(rows,columns=['type','plan','metric','mean','lo','hi'])


def evaluate(out,check):
    choices=json.loads((out/'auswahl.json').read_text())
    t=pd.read_csv(out/'validierung.csv')
    assert len(t)==K and choices=={f:pick(t,f) for f in ('PPO','Regel')}
    assert digest(out/'PPO95.zip')[0]==json.loads((out/'gewichte.json').read_text())[choices['PPO']]
    verify_logs(pd.read_csv(out/'training.csv.gz'))
    p,g=choices['Regel'].split('_')
    plans={'PPO95':PPO.load(out/'PPO95.zip',device='cpu'),'Regel95':Forecast(float(p),int(g)),
           'OhnePPO':Forecast(P,GAP),'Reserve':Forecast(.99,40),'Prognose':Forecast(.95,50),
           'Material':PPO.load(BASE/'Material.zip',device='cpu'),'Kosten':PPO.load(BASE/'Kosten.zip',device='cpu')}
    if check:
        paths=scenarios('eingang',CAL)
        for f in choices:
            r=assess(f,choices[f],plans['PPO95' if f=='PPO' else 'Regel95'],paths)
            ref=t[t.tag==choices[f]].iloc[0]
            for key in METRICS+['lower']:
                np.testing.assert_allclose(r[key],ref[key],atol=1e-7)
    paths=scenarios('eingang',TEST)
    years=[]
    for name,rule in plans.items():
        annual,ui=simulate(rule,TEST,paths,name=='PPO95',True)
        if name=='PPO95':
            demo=ui
        years.append(annual.assign(plan=name))
    y=pd.concat(years,ignore_index=True)
    assert y.groupby('seed').changes.nunique().eq(1).all()
    s=y.groupby('plan',sort=False)[METRICS].mean().reset_index()
    print(s.round(2).to_string(index=False),flush=True)
    ci=compare(y)
    for filename,df in [('jahre.csv',y),('ergebnis.csv',s),('intervalle.csv',ci),('demo.csv',demo)]:
        if check:
            pd.testing.assert_frame_equal(df,pd.read_csv(out/filename),check_dtype=False,atol=1e-7,rtol=1e-9)
        else:
            df.to_csv(out/filename,index=False)
    print('7 Verfahren, 364’000 Messwochen, 520 Vorschläge, Auswahl und Training geprüft.')


def reproduce(out,source=None):
    states=json.loads((out/'gewichte.json').read_text())
    if source:
        for tag,expected in states.items():
            seed,step=tag.split('_')
            assert digest(source/f'ppo_{seed}/stand_{step}.zip')[0]==expected
        print('27 gespeicherte Zustände geprüft.')
    else:
        seed=int(json.loads((out/'auswahl.json').read_text())['PPO'].split('_')[0])
        with TemporaryDirectory() as folder:
            train(Path(folder),seed,INTERVAL)
            for step in (0,INTERVAL):
                path=Path(folder)/f'ppo_{seed}/stand_{step}.zip'
                assert digest(path)[0]==states[f'{seed}_{step}']
            print('52’000 Trainingsschritte neu berechnet. Die Netzgewichte sind bitgleich.')


if __name__=='__main__':
    torch.set_num_threads(1)
    arg=argparse.ArgumentParser(description=__doc__)
    mode=arg.add_mutually_exclusive_group()
    mode.add_argument('--quelle',type=Path,help='Neue Modellstände auswählen und auswerten')
    mode.add_argument('--kurz',action='store_true',help='52’000 Schritte erneut trainieren')
    mode.add_argument('--vergleich',type=Path,help='Alle 27 Gewichtsprüfsummen vergleichen')
    arg.add_argument('--ziel',type=Path,default=OUT)
    args=arg.parse_args()
    if args.kurz or args.vergleich:
        reproduce(args.ziel,args.vergleich)
    else:
        if args.quelle:
            calibrate(args.quelle,args.ziel)
        evaluate(args.ziel,not args.quelle)
