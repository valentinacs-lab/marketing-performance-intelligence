-- SQLite. Tabla: mkt (data/marketing_performance.csv)
-- 1) KPIs por canal
SELECT channel, ROUND(SUM(spend)) spend, SUM(leads) leads, SUM(customers) customers,
 ROUND(SUM(spend)/SUM(leads),2) cpl, ROUND(SUM(spend)/SUM(customers),2) cac,
 ROUND(SUM(revenue)/SUM(spend),2) roas, ROUND(SUM(clicks)*100.0/SUM(impressions),2) ctr_pct,
 ROUND(SUM(qualified_leads)*100.0/SUM(leads),1) lead_quality_pct
FROM mkt GROUP BY channel ORDER BY roas DESC;
-- 2) Ranking de campañas por ROAS
SELECT channel, campaign, ROUND(SUM(spend)) spend, ROUND(SUM(spend)/SUM(customers),1) cac, ROUND(SUM(revenue)/SUM(spend),2) roas
FROM mkt GROUP BY channel, campaign ORDER BY roas;
-- 3) Tendencia mensual
SELECT substr(date,1,7) month, ROUND(SUM(spend)) spend, ROUND(SUM(revenue)) revenue, ROUND(SUM(revenue)/SUM(spend),2) roas FROM mkt GROUP BY 1;
-- 4) Fatiga de audiencia en Meta: CTR y CAC por trimestre
SELECT (CAST(substr(date,6,2) AS INT)+2)/3 q, ROUND(SUM(clicks)*100.0/SUM(impressions),2) ctr_pct, ROUND(SUM(spend)/SUM(customers),1) cac
FROM mkt WHERE channel='Meta Ads' GROUP BY 1;
