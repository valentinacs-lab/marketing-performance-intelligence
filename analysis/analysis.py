import sqlite3, json, pandas as pd
d=pd.read_csv("data/marketing_performance.csv",parse_dates=["date"])
con=sqlite3.connect(":memory:"); d.assign(date=d.date.dt.strftime("%Y-%m-%d")).to_sql("mkt",con,index=False)
def kp(g):
    s=g.sum(numeric_only=True)
    return pd.Series({"spend":s.spend,"impressions":s.impressions,"clicks":s.clicks,"leads":s.leads,"qualified":s.qualified_leads,"customers":s.customers,"revenue":s.revenue,
      "CPL":s.spend/s.leads,"CAC":s.spend/s.customers,"ROAS":s.revenue/s.spend,"CTR":s.clicks/s.impressions*100,"quality":s.qualified_leads/s.leads*100})
ch=d.groupby("channel").apply(kp).sort_values("ROAS",ascending=False)
cp=d.groupby(["channel","campaign"]).apply(kp).sort_values("ROAS")
mo=d.assign(m=d.date.dt.to_period("M").astype(str)).groupby("m").apply(kp)
q=d[d.channel=="Meta Ads"].assign(q=lambda x:x.date.dt.quarter).groupby("q").apply(kp)
tot=kp(d)
ch.to_csv("analysis/channel_summary.csv"); cp.to_csv("analysis/campaign_summary.csv"); mo.to_csv("analysis/monthly_summary.csv"); q.to_csv("analysis/meta_quarterly.csv")
k=tot.to_dict(); k["roas_below1_spend_share"]=float(cp[cp.ROAS<1].spend.sum()/tot.spend*100)
k["meta_cpl"]=float(ch.loc["Meta Ads","CPL"]); k["search_cpl"]=float(ch.loc["Google Search","CPL"]); k["meta_cac"]=float(ch.loc["Meta Ads","CAC"]); k["search_cac"]=float(ch.loc["Google Search","CAC"])
k["meta_ctr_q3"]=float(q.loc[3,"CTR"]); k["meta_ctr_q2"]=float(q.loc[2,"CTR"]); k["meta_cac_q3"]=float(q.loc[3,"CAC"]); k["meta_cac_q2"]=float(q.loc[2,"CAC"])
json.dump(k,open("analysis/kpis.json","w"),indent=2); print(json.dumps(k,indent=1)); print(ch.round(2)); print(cp.round(2))
# validación SQL == pandas
sq=pd.read_sql("SELECT channel, ROUND(SUM(revenue)/SUM(spend),2) roas FROM mkt GROUP BY channel",con).set_index("channel").roas
assert (sq.round(2)==ch.ROAS.round(2).reindex(sq.index)).all(); print("OK: SQL coincide con pandas")
