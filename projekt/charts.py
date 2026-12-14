"""Erstellt Abbildungen aus den gespeicherten Ergebnissen. Kein Training nötig."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

BASE = Path(__file__).resolve().parent
DATA, PLOTS = BASE / "results", BASE / "figures"
PLOTS.mkdir(exist_ok=True)
INK, GRID, FAINT = "#122b47", "#d9e2ea", "#4c6377"
GREEN, BLUE, GREY, RUST = "#007969", "#3056be", "#586b81", "#ce5835"
COLORS = {"SAP": GREY, "Forecast": GREEN, "PPO": BLUE}
plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":9.3, "text.color":INK,
    "xtick.color":FAINT, "ytick.color":FAINT, "axes.spines.top":False,
    "axes.spines.right":False,"axes.spines.left":False, "axes.spines.bottom":False,
    "xtick.major.size":0,"ytick.major.size":0,"axes.labelcolor":FAINT,
    "axes.titleweight":"bold","axes.titlecolor":INK,"svg.fonttype":"none"})

def number(x):
    return f"{x:,.0f}".replace(",","’")

def finish(fig, name):
    fig.savefig(PLOTS/f"{name}.png", dpi=200, facecolor="white")
    fig.savefig(PLOTS/f"{name}.svg",facecolor="white")
    plt.close(fig)

def costs():
    df = pd.read_csv(DATA/"kpi.csv",index_col=0).loc[["Forecast","PPO","SAP"]]
    fig, ax = plt.subplots(figsize=(8,2.13))
    fig.subplots_adjust(left=.115,right=.99,top=.81,bottom=.04)
    values = np.zeros(3)
    for title,key,c in [("Bestellungen","order_chf","#183858"),("Lager","holding_chf","#197e77"),
                        ("Rückstand","backlog_chf","#536fbf"),("Verschrottung","scrap_chf","#e88346")]:
        nums = df[key].to_numpy()
        ax.barh(df.index, nums, left=values, height=.58, label=title, color=c)
        for i,n in enumerate(nums):
            if n > 5000:
                ax.text(values[i]+n/2,i,number(n),ha="center",va="center",
                        color="white",fontsize=9.5,weight="bold")
        values += nums
    for i,v in enumerate(values):
        ax.text(v+1250,i,number(v),ha="left",va="center",color=INK,weight="bold")
    ax.set_xlim(0,93000)
    ax.set_xticks([])
    ax.invert_yaxis()
    ax.legend(ncol=4,loc="lower left",bbox_to_anchor=(-.13,1),frameon=False,
              handlelength=1,handletextpad=.5,columnspacing=1.5)
    finish(fig,"kosten")

def learning():
    fig,(ax,bx)=plt.subplots(2,1,figsize=(8,4.35),sharex=True)
    fig.subplots_adjust(top=.83,bottom=.12,left=.09,right=.97,hspace=.42)
    for run,lr,col in [("A","0.0003",GREY),("B","0.001",BLUE)]:
        t = pd.read_csv(DATA/f"ppo_{run}_250_742_train.csv")
        v = pd.read_csv(DATA/f"ppo_{run}_250_742_valid.csv")
        block=t.groupby(t.index//200).agg({"steps":"max","episode_reward":"mean"})
        ax.plot(block.steps/1000,block.episode_reward,color=col,lw=1.8,
                label=f"Lauf {run}   ·   Lernrate {lr}")
        bx.plot(v.steps/1000,v.mean_chf/1000,marker="o",ms=4,color=col,lw=1.7)
    ax.set_title("Training   /   Reward pro Jahr, Mittel aus je 200 Episoden",loc="left",fontsize=10,pad=7)
    bx.set_title("Validierung   /   mittlere Jahreskosten in Tsd. CHF",loc="left",fontsize=10,pad=7)
    ax.set_yticks([-120,-105,-90,-75])
    ax.set_ylim(-122,-69)
    bx.set_yticks([70,72,74,76,78])
    bx.set_ylim(68.,78.5)
    bx.set_xlim(0,525)
    bx.set_xticks([0,52,104,156,208,260,312,364,416,468,520])
    bx.set_xlabel("Trainingsschritte in Tausend",labelpad=5)
    for a in (ax,bx):
        a.set_axisbelow(True)
        a.grid(axis="y",color=GRID,lw=.65)
    best=v.loc[v.mean_chf.idxmin()]
    x,y=best.steps/1000,best.mean_chf/1000
    bx.scatter(x,y,s=73,edgecolor="white",linewidth=1.4,color=GREEN,zorder=10)
    bx.annotate(f"{number(best.mean_chf)} CHF",xy=(x,y),xytext=(x+5,y+5.3),ha="center",
                color=GREEN,weight="bold",arrowprops={"arrowstyle":"-","color":GREEN,"lw":1.25})
    fig.legend(ncol=2,loc="upper left",bbox_to_anchor=(.073,1.015),frameon=False)
    finish(fig,"training")

def trajectory():
    df = pd.read_csv(DATA/"example.csv")
    ref = df[df.policy=="SAP"]
    w=ref.week.to_numpy()
    fig,axes=plt.subplots(4,1,figsize=(8,4.7),sharex=True,
            gridspec_kw={"height_ratios":[2.65,1,1,1]})
    fig.subplots_adjust(top=.84,bottom=.105,left=.12,right=.975,hspace=.19)
    ax=axes[0]
    for a in axes:
        a.set_axisbelow(True)
        a.grid(axis="y",color=GRID,lw=.65)
        for k in ref.week[ref.countdown==4]:
            a.axvspan(k-.5,k+3.5,color="#fae5d2",zorder=-5)
            a.axvline(k+3.5,color=RUST,ls="--",lw=1,zorder=6)
    ax.bar(w,ref.demand,color="#cedae5",width=.75,zorder=1)
    ax.axhline(0,color=FAINT,lw=.8)
    for j,(name,c) in enumerate(COLORS.items(),1):
        z=df[df.policy==name]
        ax.plot(w,z.inventory-z.backlog,ls=["","--","-",":"][j],color=c,
                lw=[0,1.3,1.6,2.3][j],zorder=j+1)
        a=axes[j]
        a.bar(w,z.order,color=c,width=.72)
        a.set_yticks([0,60])
        a.set_ylim(0,65)
        a.text(-.063,.5,name,transform=a.transAxes,ha="right",va="center",
               fontsize=9,weight="bold",color=c)
    ax.set_yticks([-40,0,40,80,120])
    ax.set_ylim(-45,120)
    ax.set_title("Nettobestand nach Verbrauch und vor Entsorgung    /    Tsd. Stück",loc="left",fontsize=9.7,pad=6)
    axes[-1].set_xticks([1,4,8,12,16,20,24,28,32,36,40,44,48,52])
    axes[-1].set_xlim(.4,52.6)
    axes[-1].set_xlabel("Bestellmengen in Tsd. Stück nach Kalenderwoche",labelpad=5)
    handles=[Line2D([],[],color=c,lw=2,ls=ls,label=k) for (k,c),ls in zip(COLORS.items(),["--","-",":"])]
    handles += [Patch(color="#cedae5",label="Bedarf"),Patch(color="#fae5d2",label="Vorwarnzeit"),
                Line2D([],[],color=RUST,lw=1.5,ls="--",label="Wechsel")]
    fig.legend(handles=handles,ncol=6,loc="upper left",bbox_to_anchor=(.01,1),
               frameon=False,handlelength=1.5,handletextpad=.45,columnspacing=1,fontsize=9.3)
    finish(fig,"verlauf")


if __name__=="__main__":
    costs()
    learning()
    trajectory()
