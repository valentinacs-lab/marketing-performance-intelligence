# 02 · Marketing Performance Intelligence

> **Datos ficticios.** *Nova Wellness* es una marca inventada y los datos son sintéticos (`data/generate_data.py`, semilla fija). Ninguna cifra corresponde a una empresa o cliente real.

![Dashboard](dashboard/marketing_dashboard.png)

## Problema de negocio
La marca invirtió ~$695K en cinco canales durante 2025. La dirección pregunta: **¿qué canales y campañas crean clientes rentables y dónde se está desperdiciando presupuesto?** Los reportes de plataforma muestran CPL y clics; la decisión necesita CAC, calidad del lead y ROAS.

## Datos
`data/marketing_performance.csv`: 3.650 filas (día × campaña) de Meta Ads, Google Search, Google Display, LinkedIn Ads y Email, con inversión, impresiones, clics, leads, leads calificados, clientes e ingresos. Origen: sintético, con patrones de negocio incluidos a propósito (fatiga de audiencia en Meta en el T3, campañas de marca y remarketing eficientes, campañas de adquisición fría deficitarias).

## Herramientas y metodología
Python (pandas, matplotlib), SQL (SQLite), DAX/Power Query (`powerbi/`).
Embudo completo (impresión → clic → lead → lead calificado → cliente) por canal y campaña; CPL, CAC, ROAS, CTR y calidad de lead; análisis de tendencia mensual y por trimestre; validación cruzada SQL vs pandas (`analysis/analysis.py`).

## Hallazgos
1. **El CPL engaña.** Meta tiene el CPL más bajo ($6,6 vs $8,1 de Search) pero un CAC de **$71 vs $40** porque solo 43% de sus leads son calificados (65% en Search).
2. **45% de la inversión rinde ROAS < 1:** Google Display, LinkedIn Ads, Search-Competencia y Meta-Prospecting.
3. **Posible fatiga de audiencia en Meta (T3):** CTR 1,54% → 1,20% y CAC $66 → $86.
4. **Email y Search-Marca rinden más (10x y 5,5x)**, pero capturan demanda que ya existe: no escalan linealmente.

## Recomendaciones
- Mover presupuesto de campañas con ROAS < 1 hacia Remarketing, Search-Genérico y Email, con una prueba de 30 días y criterio de salida.
- Rotar creativos y audiencias en Meta antes del T3 y optimizar por CAC.
- Medir incrementalidad (prueba geográfica o de exclusión) antes de escalar Marca y Remarketing.

## Reproducir
```bash
pip install -r requirements.txt
python data/generate_data.py
python analysis/analysis.py
python dashboard/build_dashboard.py
```

## Limitaciones
ROAS = ingresos de la primera compra / inversión (sin valor de vida del cliente ni atribución multitoque). Datos sintéticos: demuestran proceso y criterio, no resultados de mercado.
