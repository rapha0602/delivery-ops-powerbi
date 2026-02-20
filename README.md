# 🚚 DeliveryOps – Logistics Control Tower (Power BI)

Projeto de Business Intelligence focado em análise operacional de delivery,
simulando um ambiente real de central de operações.

## 🎯 Objetivo
Monitorar SLA, atrasos, performance de entregadores, regiões críticas
e eficiência operacional através de um dashboard interativo.

## 📊 Principais KPIs
- Receita
- Total de Pedidos
- Ticket Médio
- On-time %
- Atraso Médio (min)
- Percentil 95 de Atrasos
- SLA Prometido vs Tempo Real

## 🗂 Estrutura
- `data/` → datasets sintéticos (CSV)
- `scripts/` → geração dos dados
- `pbip/` → projeto Power BI (formato versionável)
- `docs/screenshots/` → imagens do dashboard

## 🛠 Como rodar

1) Gere os dados:
```bash
python3 scripts/generate_data.py
```

2) Abra o Power BI Desktop  
3) Importe os CSVs da pasta `data/`  
4) Modele (modelo estrela recomendado) e salve como **.pbip** dentro de `pbip/`  

## 🧠 Diferenciais técnicos
- Modelagem estrela (fato `orders` + dimensões)
- DAX com percentil (P95) e métricas operacionais
- Análise de atraso por região e por causa

## ✅ Sugestão de páginas do dashboard
**Página 1 – Operations Overview**
- Cards: Receita, Pedidos, Ticket Médio, On-time %, Atraso Médio, P95
- Linha: On-time % por dia
- Barras: Atraso por região (Top 10)
- Barras/Treemap: Receita por categoria
- Segmentadores: cidade, categoria, turno, veículo, período

**Página 2 – Diagnóstico**
- Matriz: Região → Categoria
- Dispersão: Distância vs Tempo Real (cor por on-time)
- Tabela: Top pedidos mais atrasados

---

> Dica: depois que você salvar o `.pbip` dentro de `pbip/`, o repositório fica bem versionável no GitHub.
