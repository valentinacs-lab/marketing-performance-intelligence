"""Dashboard v2 (diseño ejecutivo). Datos FICTICIOS (Nova Wellness). Ejecutar desde la raíz del repo."""
import json, sys, pandas as pd, numpy as np; sys.path.insert(0,"dashboard"); from style import *
k=json.load(open("analysis/kpis.json")); c=pd.read_csv("analysis/campaign_summary.csv"); q=pd.read_csv("analysis/meta_quarterly.csv")
c["name"]=c.channel+" · "+c.campaign; c=c.sort_values("ROAS")
fig,bg=new()
header(bg,"02 · Marketing Performance Intelligence",f"El {k['roas_below1_spend_share']:.0f}% de la inversión está en campañas que no recuperan su costo",
 "Nova Wellness (empresa ficticia) · 5 canales, 2025 · datos sintéticos, ver README")
kpis(bg,[("Inversión total",f"\\${k['spend']/1e3:.0f}K",f"{k['customers']/1e3:.1f}K clientes captados",BLUE),("ROAS global",f"{k['ROAS']:.1f}x","ingreso por cada \\$1 invertido",TEAL),
 ("CAC promedio",f"\\${k['CAC']:.0f}",f"CPL \\${k['CPL']:.2f} · ojo: el CPL no es rentabilidad",AMB),("Inversión con ROAS < 1",f"{k['roas_below1_spend_share']:.0f}%","campañas que pierden dinero",RED)])
ax=panel(fig,bg,60,370,1060,530,"ROAS por campaña (veces)","Línea de equilibrio en 1,0x: por debajo, la campaña no recupera su inversión",pad=(290,86,70,34))
col=[RED if v<1 else (AMB if v<2 else TEAL) for v in c.ROAS]; ax.barh(c.name,c.ROAS,color=col,height=.62); ax.axvline(1,color=TXT,lw=1.6,ls="--")
for i,v in enumerate(c.ROAS): ax.text(max(v,1)+.15,i,f"{v:.1f}x",va="center",color=TXT,fontsize=11.5,fontweight="bold")
ax.set_xlim(0,max(c.ROAS)*1.15); ax.set_xticks([]); ax.tick_params(labelsize=11.5,colors=TXT)
ax=panel(fig,bg,1144,370,716,530,"Meta Ads: CAC por trimestre (USD)","El CAC subió en T3, cuando el CTR cayó (fatiga creativa)",pad=(34,86,30,70))
x=np.arange(len(q)); pk=int(q.CAC.idxmax()); ax.bar(x,q.CAC,color=[RED if i==pk else BLUE for i in range(len(q))],width=.55)
for i,v in enumerate(q.CAC): ax.text(i,v+2,f"\\${v:.0f}",ha="center",color=TXT,fontsize=14,fontweight="bold")
ax.set_xticks(x); ax.set_xticklabels([f"T{int(a)}\nCTR {c_:.2f}%".replace(".",",") for a,c_ in zip(q.q,q.CTR)]); ax.set_ylim(0,q.CAC.max()*1.4); ax.set_yticks([]); ax.tick_params(labelsize=12.5,colors=TXT)
note(ax,(pk,q.CAC.iloc[pk]),(0.0,q.CAC.max()*1.28),f"T{int(q.q.iloc[pk])}: CAC +{(q.CAC.iloc[pk]/q.CAC.iloc[pk-1]-1)*100:.0f}% vs T{int(q.q.iloc[pk-1])}",RED)
strip(bg,"Qué haría",f"1) Mover presupuesto de campañas con ROAS < 1 a Email y Search-Marca.   2) Renovar creatividades de Meta.   3) Optimizar por CAC, no por CPL.")
footer(bg,"Datos sintéticos generados con data/generate_data.py (semilla fija). Sin relación con empresas o clientes reales.")
fig.savefig("dashboard/marketing_dashboard.png",dpi=100,facecolor=BG)
