"""Datos FICTICIOS (sintéticos) de campañas de marketing de 'Nova Wellness', una marca inventada de e-commerce.
Ninguna cifra corresponde a una empresa o cliente real. Semilla fija = reproducible."""
import numpy as np, pandas as pd
rng=np.random.default_rng(7)
# canal: (CPM base, CTR, tasa lead, tasa calificación, tasa cierre, ticket)
# canal: (CPC, CTR, tasa lead s/clic, tasa calificación, tasa cierre, ticket)
ch={"Meta Ads":(0.55,0.0130,0.080,0.42,0.20,85),"Google Search":(1.10,0.052,0.090,0.55,0.24,90),
    "Google Display":(0.35,0.0045,0.030,0.30,0.12,70),"LinkedIn Ads":(5.20,0.0065,0.050,0.55,0.20,230),"Email":(0.05,0.030,0.050,0.50,0.25,80)}
camps={"Meta Ads":["Prospecting-Frío","Remarketing","Lookalike"],"Google Search":["Marca","Genérico","Competencia"],
       "Google Display":["Awareness"],"LinkedIn Ads":["B2B-Decisores"],"Email":["Newsletter","Carrito-Abandonado"]}
share={"Meta Ads":0.40,"Google Search":0.28,"Google Display":0.11,"LinkedIn Ads":0.11,"Email":0.10}
days=pd.date_range("2025-01-01","2025-12-31"); rows=[]
for d in days:
    season={11:1.3,12:1.4,1:.9,2:.9}.get(d.month,1.0)
    for c,(cpc,ctr,lr,qr,cr,tk) in ch.items():
        for cp in camps[c]:
            base=1800*share[c]/len(camps[c])*season*(1.1 if d.weekday()<5 else .8)
            budget=base*rng.uniform(.85,1.15)
            c_cpc,c_ctr,c_lr,c_qr,c_cr=cpc,ctr,lr,qr,cr
            if c=="Meta Ads" and d.month in (7,8,9): c_ctr*=.78; c_cpc*=1.3          # fatiga de audiencia en el T3
            if cp=="Remarketing": c_ctr*=2.0; c_lr*=1.3; c_qr*=1.25; c_cr*=1.3; c_cpc*=1.1
            if cp=="Prospecting-Frío": c_qr*=.75; c_cr*=.8
            if cp=="Lookalike": c_lr*=1.1
            if cp=="Competencia": c_cr*=.65; c_cpc*=1.5
            if cp=="Marca": c_cpc*=.35; c_cr*=1.5; c_qr*=1.3
            if cp=="Genérico": c_cr*=1.0
            clicks=int(budget/c_cpc); imp=int(clicks/c_ctr)
            leads=rng.binomial(clicks,min(c_lr,.9)); ql=rng.binomial(leads,min(c_qr,.95)); cust=rng.binomial(ql,min(c_cr,.9))
            rev=round(float(cust*tk*rng.uniform(.9,1.15)),2)
            rows.append((d.date(),c,cp,round(budget,2),imp,clicks,leads,ql,cust,rev))
df=pd.DataFrame(rows,columns=["date","channel","campaign","spend","impressions","clicks","leads","qualified_leads","customers","revenue"])
df.to_csv("data/marketing_performance.csv",index=False); print(len(df),"filas | inversión",round(df.spend.sum()),"| ingresos",round(df.revenue.sum()))
