import pandas as pd,numpy as np,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
from scipy import stats
exec(open("milex_income_regression.py").read().split("d=pd.read_csv")[0])   # reuse ols() and design()
d=pd.read_csv("milex_edi_2024_income.csv");p=d[d.milex>0].copy();p["lm"]=np.log(p.milex)
order=["Low income","Lower middle income","Upper middle income","High income"]
col=dict(zip(order,["#84b9f3","#519ced","#2370cd","#0e3d7e"]))
INK,SEC,GRID,AX="#191919","#666666","#e7e7e7","#c2c2c2"
ln2=np.log(2)
def est(df,inc=True):
    X,nm=design(df,["lm"],inc=inc);m=ols(df.edi,X,nm);lo,hi=m["ci"]["lm"]
    return m["b"]["lm"]*ln2,lo*ln2,hi*ln2,m["p"]["lm"],m["n"]
gulf=["SAU","OMN","KWT","BHR","QAT","ARE"]
specs=[("Spending alone (no income control)",est(p,False)),
       ("Adjusted for income group",est(p)),
       ("  … excluding Ukraine",est(p[p["Country Code"]!="UKR"])),
       ("  … excluding top 5% of spenders",est(p[p.milex<p.milex.quantile(.95)])),
       ("  … excluding four Gulf states",est(p[~p["Country Code"].isin(gulf)]))]
for s in specs: print(s[0],[round(x,3) for x in s[1]])
pd.DataFrame([(s[0].strip(),)+tuple(s[1]) for s in specs],columns=["spec","per_doubling","ci_low","ci_high","p","n"]).round(4).to_csv("regression_estimates.csv",index=False)
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,6),gridspec_kw={"width_ratios":[1.55,1],"wspace":.62})
for g in order:
    gg=p[p.IncomeGroup==g];a.scatter(gg.milex,gg.edi,s=34,color=col[g],edgecolor="white",linewidth=.7,label=f"{g} (n={len(gg)})",zorder=3)
    k,c=np.polyfit(gg.lm,gg.edi,1);xs=np.linspace(*np.percentile(gg.lm,[8,92]),50);a.plot(np.exp(xs),k*xs+c,color=col[g],lw=2,zorder=2)
a.set_xscale("log");a.set_xticks([.2,.5,1,2,5,10,30]);a.set_xticklabels(["0.2%","0.5%","1%","2%","5%","10%","30%"]);a.set_ylim(0,1)
a.set_xlabel("Military spending, % of GDP (log scale)",color=SEC);a.set_ylabel("Electoral Democracy Index (0–1)",color=SEC)
a.set_title("Spending vs democracy, by income group",loc="left",weight="bold",fontsize=11,color=INK)
lab={"UKR":"Ukraine","SAU":"Saudi Arabia","ISR":"Israel","BGD":"Bangladesh","USA":"United States","RUS":"Russia"}
off={"UKR":(-8,8),"SAU":(6,-3),"ISR":(6,3),"BGD":(-70,-36),"MLI":(6,-2),"NPL":(6,4),"USA":(6,3),"RUS":(6,3)}
for _,r in p[p["Country Code"].isin(lab)].iterrows():
    a.annotate(lab[r["Country Code"]],(r.milex,r.edi),xytext=off[r["Country Code"]],textcoords="offset points",fontsize=8.5,color=INK,ha="right" if r["Country Code"] in ("UKR","BGD") else "left",arrowprops=dict(arrowstyle="-",color=SEC,lw=.8) if r["Country Code"]=="BGD" else None)
leg=a.legend(fontsize=8.5,loc="upper left",bbox_to_anchor=(-0.02,-0.13),ncol=2,frameon=False,labelcolor=SEC,title="World Bank income group",title_fontsize=8.5);leg.get_title().set_color(SEC)
y=np.arange(len(specs))[::-1]
for yi,(n_,(e,lo,hi,pv,nn)) in zip(y,specs):
    c="#666666" if yi==y[0] else "#2370cd"
    b.plot([lo,hi],[yi,yi],color=c,lw=2,solid_capstyle="round",zorder=2);b.scatter([e],[yi],s=60,color=c,edgecolor="white",linewidth=1,zorder=3)
    b.text(hi+.006,yi,f"{e:+.3f}".replace("-","−"),va="center",fontsize=8.5,color=INK)
b.axvline(0,color=AX,lw=1,zorder=1);b.set_yticks(y);b.set_yticklabels([s[0] for s in specs],fontsize=8.5,color=INK)
b.set_xlim(-.115,.045);b.set_xticks([-.1,-.05,0]);b.set_xticklabels(["−0.10","−0.05","0"]);b.set_xlabel("Change in democracy score per doubling of spending\n(point = estimate, line = 95% interval)",color=SEC,fontsize=9)
b.set_title("Link between doubling spending and democracy",loc="left",weight="bold",fontsize=11,color=INK)
for x in (a,b):
    for sp in ["top","right"]: x.spines[sp].set_visible(False)
    for sp in ["left","bottom"]: x.spines[sp].set_color(AX)
    x.tick_params(colors=SEC);x.grid(axis="y" if x is a else "x",color=GRID,lw=.8,zorder=0);x.set_axisbelow(True)
b.tick_params(axis="y",length=0)
fig.text(.06,-.2,"Sources: SIPRI via World Bank (MS.MIL.XPND.GD.ZS) and World Bank income groups; V-Dem v16. 147 countries with spending above zero, 2024.\nLeft: lines are fitted within each income group. Right: OLS on log spending with robust (HC3) standard errors. Analysis: politixplume.me",fontsize=7.5,color=SEC)
plt.savefig("chart_milex_income.png",dpi=200,bbox_inches="tight",facecolor="white")
