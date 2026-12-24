import pandas as pd, numpy as np
from scipy import stats
def ols(y,X,names):
    X=np.asarray(X,float);y=np.asarray(y,float);n,k=X.shape
    XtXi=np.linalg.inv(X.T@X);b=XtXi@X.T@y;e=y-X@b
    h=np.einsum("ij,jk,ik->i",X,XtXi,X)           # leverage
    meat=X.T@(X*((e/(1-h))**2)[:,None]);V=XtXi@meat@XtXi   # HC3
    se=np.sqrt(np.diag(V));t=b/se;p=2*stats.t.sf(abs(t),n-k)
    ci=np.c_[b-stats.t.ppf(.975,n-k)*se,b+stats.t.ppf(.975,n-k)*se]
    r2=1-(e@e)/((y-y.mean())@(y-y.mean()))
    return dict(b=dict(zip(names,b)),se=dict(zip(names,se)),p=dict(zip(names,p)),ci=dict(zip(names,map(tuple,ci))),r2=r2,n=n,fit=X@b)
def design(df,xcols,inc=True):
    cols=[np.ones(len(df))]+[df[c].values for c in xcols];nm=["const"]+xcols
    if inc:
        for g in ["Lower middle income","Upper middle income","High income"]:
            cols.append((df.IncomeGroup==g).astype(float).values);nm.append(g)
    return np.column_stack(cols),nm
d=pd.read_csv("milex_edi_2024.csv").rename(columns={"v2x_polyarchy":"edi"})
order=["Low income","Lower middle income","Upper middle income","High income"]
d["incn"]=d.IncomeGroup.map({k:i+1 for i,k in enumerate(order)})
print("n",len(d))
print(d.groupby("IncomeGroup").agg(n=("edi","size"),edi_mean=("edi","mean"),milex_mean=("milex","mean"),milex_med=("milex","median")).reindex(order).round(3))
print("spearman income-edi",[round(x,3) for x in stats.spearmanr(d.incn,d.edi)],"income-milex",[round(x,3) for x in stats.spearmanr(d.incn,d.milex)])
for g in order:
    gg=d[d.IncomeGroup==g];r=stats.spearmanr(gg.milex,gg.edi);p=stats.pearsonr(gg.milex,gg.edi)
    print(f"{g:22s} n={len(gg):3d} spearman={r[0]:.2f} (p={r[1]:.3f}) pearson={p[0]:.2f} (p={p[1]:.3f})")
X,nm=design(d,["milex"],inc=False);m1=ols(d.edi,X,nm)
X,nm=design(d,["milex"]);m2=ols(d.edi,X,nm)
print("RAW   milex coef",round(m1["b"]["milex"],4),"se",round(m1["se"]["milex"],4),"p",round(m1["p"]["milex"],3),"CI",np.round(m1["ci"]["milex"],4),"R2",round(m1["r2"],3))
print("ADJ   milex coef",round(m2["b"]["milex"],4),"se",round(m2["se"]["milex"],4),"p",round(m2["p"]["milex"],3),"CI",np.round(m2["ci"]["milex"],4),"R2",round(m2["r2"],3))
for k in nm[2:]: print("   ",k,round(m2["b"][k],3),"p",round(m2["p"][k],4))
print("const",round(m2["b"]["const"],3))
p=d[d.milex>0].copy();p["lm"]=np.log(p.milex)
X,nm=design(p,["lm"],inc=False);l1=ols(p.edi,X,nm);X,nm=design(p,["lm"]);l2=ols(p.edi,X,nm)
print("LOG raw",round(l1["b"]["lm"],3),"p",round(l1["p"]["lm"],3),"| adj",round(l2["b"]["lm"],3),"p",round(l2["p"]["lm"],3),"CI",np.round(l2["ci"]["lm"],3),"n",l2["n"])
for lab,dd in [("noUKR",d[d["Country Code"]!="UKR"]),("drop top5%",d[d.milex<d.milex.quantile(.95)])]:
    X,nm=design(dd,["milex"]);m=ols(dd.edi,X,nm);Xr,nr=design(dd,["milex"],inc=False);mr=ols(dd.edi,Xr,nr)
    print(lab,len(dd),"raw",round(mr["b"]["milex"],4),"p",round(mr["p"]["milex"],3),"| adj",round(m["b"]["milex"],4),"p",round(m["p"]["milex"],3),"CI",np.round(m["ci"]["milex"],4))
X,nm=design(d,["milex"]);m=ols(d.edi,X,nm);d["fit"]=m["fit"];d["resid"]=d.edi-d.fit
print(d[d["Country Code"].isin(["BGD","IND","PAK","LKA","NPL"])][["Country Name","IncomeGroup","milex","edi","fit","resid"]].round(3).to_string(index=False))
d.to_csv("milex_edi_2024_income.csv",index=False)
