import pandas as pd, numpy as np
from scipy import stats
D="/mnt/user-data/uploads/Military expenditure/Data/API_MS.MIL.XPND.GD.ZS_DS2_en_csv_v2_259598/"
w=pd.read_csv(D+"API_MS.MIL.XPND.GD.ZS_DS2_en_csv_v2_259598.csv",skiprows=4)
m=pd.read_csv(D+"Metadata_Country_API_MS.MIL.XPND.GD.ZS_DS2_en_csv_v2_259598.csv")
ctry=m[m.Region.notna()][["Country Code","Region","IncomeGroup"]]
w=w.merge(ctry,on="Country Code")
print("countries",len(w)); print({y:w[str(y)].notna().sum() for y in range(2019,2026) if str(y) in w})
v=pd.read_csv("/home/claude/vdem/V-Dem-CY-Core-v16.csv",usecols=["country_name","country_text_id","year","v2x_polyarchy"])
Y=2024
x=w[["Country Name","Country Code","Region","IncomeGroup",str(Y)]].rename(columns={str(Y):"milex"}).dropna()
d=x.merge(v[v.year==Y],left_on="Country Code",right_on="country_text_id",how="inner")
print("merged",len(d)); print("unmatched:",sorted(set(x["Country Code"])-set(d["Country Code"])))
d["log_milex"]=np.log(d.milex)
r=stats.pearsonr(d.milex,d.v2x_polyarchy); s=stats.spearmanr(d.milex,d.v2x_polyarchy); rl=stats.pearsonr(d.log_milex,d.v2x_polyarchy)
print("pearson",r,"spearman",s,"pearson log",rl)
print(d.milex.describe())
sl=stats.linregress(d.log_milex,d.v2x_polyarchy);print("slope log",sl.slope,sl.intercept,sl.rvalue**2,sl.pvalue)
print(d.sort_values("milex",ascending=False).head(12)[["Country Name","milex","v2x_polyarchy"]].round(3).to_string(index=False))
# robustness: drop top 5% spenders
t=d[d.milex<d.milex.quantile(.95)];print("drop top5%",stats.pearsonr(t.milex,t.v2x_polyarchy),len(t))
# by region spearman
for g,gg in d.groupby("Region"): print(g,len(gg),round(stats.spearmanr(gg.milex,gg.v2x_polyarchy)[0],2),round(stats.spearmanr(gg.milex,gg.v2x_polyarchy)[1],3))
sa=["BGD","IND","PAK","LKA","NPL","BTN","MDV","AFG"]
print(d[d["Country Code"].isin(sa)][["Country Name","milex","v2x_polyarchy"]].round(3).to_string(index=False))
print("median milex",d.milex.median())
d.to_csv("milex_edi_2024.csv",index=False)
