# Merchant Acceptance & Spend Analytics Pipeline

> An end-to-end analytics system that mirrors how payment networks profile merchant behaviour — from raw transactions to propensity-scored, Tableau-ready outputs.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square) ![PySpark](https://img.shields.io/badge/PySpark-3.x-orange?style=flat-square) ![XGBoost](https://img.shields.io/badge/XGBoost-Propensity_Model-green?style=flat-square) ![Airflow](https://img.shields.io/badge/Airflow-Weekly_DAG-red?style=flat-square) ![License](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)

---

## What This Is

Most merchant analytics projects stop at a dashboard. This one doesn't.

This pipeline was built to simulate what a payments company actually does with transaction data segment merchants by spend behaviour, flag dormant accounts early, and score which merchants are most likely to grow network volume. Everything runs end-to-end: ingest raw data, clean it, compute KPIs in SQL, cluster merchants, train a propensity model, and ship Tableau-ready outputs all orchestrated weekly by Airflow.

It's built on the [UCI Online Retail II dataset](https://archive.ics.uci.edu/ml/datasets/Online+Retail+II) (~1M transactions, 4,000+ merchants), but the architecture is designed to drop in a real payment feed without changing anything downstream.

---

## Architecture

```
UCI Online Retail II (~1M rows)
            │
            ▼
   ┌─────────────────┐
   │  Data Ingestion  │  Python — pulls, validates, and loads raw transactions
   └────────┬────────┘
            │
            ▼
   ┌──────────────────────┐
   │  Cleaning & Features  │  PySpark — cancellations, nulls, merchant aggregates
   └────────┬─────────────┘
            │
            ▼
   ┌──────────────────────┐
   │   SQLite / BigQuery   │  SQL KPI layer — volume, basket size, MoM growth
   └────────┬─────────────┘
            │
            ▼
   ┌───────────────────┐
   │   Segmentation    │  KMeans - High Value / Rising / Stable / Dormant
   └────────┬──────────┘
            │
            ▼
   ┌──────────────────────┐
   │  Propensity Model    │  XGBoost - likelihood to increase network volume
   └────────┬─────────────┘
            │
            ▼
   ┌──────────────────────────────┐
   │  Tableau CSVs + Charts       │  Segment-level dashboards, spend trends
   └────────┬─────────────────────┘
            │
            ▼
   ┌──────────────────┐
   │  Airflow DAG     │  Weekly rerun - fully automated, no manual steps
   └──────────────────┘
```

---

## Key Findings

| # | Finding |
|---|---------|
| 1 | **High Value merchants** (top tier) contribute **60%+ of simulated network volume** despite being a small fraction of the merchant base. |
| 2 | Merchants showing **rising frequency and basket size together** have the **highest uplift propensity** these are the priority re-engagement targets. |
| 3 | **Dormant merchants** show consistent **month-over-month spend declines** and can be flagged automatically before churn occurs. |

---

## Pipeline Steps

### 1. Data Ingestion
Loads the UCI Online Retail II dataset into SQLite locally (or BigQuery in cloud mode). Performs schema validation and basic integrity checks before anything else touches the data.

### 2. Cleaning & Feature Engineering
PySpark handles the heavy lifting cancellation reversal, missing `CustomerID` imputation, currency normalisation, and building merchant-level aggregates (total spend, order count, avg basket size, active days).

### 3. KPI Analysis
SQL layer computes the core metrics used downstream:
- **Total volume** and **transaction count** per merchant
- **Average basket size** and **order frequency**
- **Month-over-month growth** rate
- **Dormancy flag** merchants with no activity in the last 60 days

### 4. Merchant Segmentation (KMeans)
Clusters merchants into four behavioural tiers based on spend features:

| Segment | Description |
|---------|-------------|
| High Value | Large volume, high frequency — core network contributors |
| Rising | Growing basket size and frequency — prime for investment |
| Stable | Consistent but flat — maintain and monitor |
| Dormant | Declining MoM spend — flag for re-engagement |

### 5. Propensity Model (XGBoost)
Binary classifier trained on engineered spend features to score each merchant's likelihood of increasing network volume in the next period. Feature importance is logged for interpretability.

### 6. Output & Orchestration
Exports segment-level CSVs ready for Tableau ingestion, plus inline matplotlib charts for quick inspection. An Airflow DAG reruns the full pipeline every week no manual steps required.

---

## Dataset

**UCI Online Retail II**
~1 million rows · 8 columns · UK-based e-commerce transactions · 2009–2011

```
InvoiceNo | StockCode | Description | Quantity | InvoiceDate | Price | CustomerID | Country
```

→ [Download from UCI ML Repository](https://archive.ics.uci.edu/ml/datasets/Online+Retail+II)

---

## Tech Stack

| Layer | Tools |
|-------|-------|
| Ingestion | Python 3.10+, pandas |
| Processing | PySpark 3.x |
| Storage | SQLite (local), BigQuery (cloud) |
| Segmentation | scikit-learn (KMeans) |
| Modelling | XGBoost |
| Visualisation | matplotlib, Tableau |
| Orchestration | Apache Airflow |
| Infrastructure | Docker, docker-compose |

---

## Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the full pipeline
python src/pipeline.py
```

## Run with Docker

```bash
# Build and start all services (includes Airflow)
docker-compose up --build

# Airflow UI available at → http://localhost:8080
```

---

## Project Structure

```
.
├── src/
│   ├── pipeline.py          # Main entry point
│   ├── ingest.py            # Data loading & validation
│   ├── clean.py             # PySpark cleaning & features
│   ├── kpis.sql             # SQL KPI definitions
│   ├── segment.py           # KMeans segmentation
│   └── model.py             # XGBoost propensity model
├── dags/
│   └── weekly_pipeline.py   # Airflow DAG
├── outputs/
│   ├── tableau/             # Tableau-ready CSVs
│   └── charts/              # Inline visualisations
├── docker-compose.yml
├── requirements.txt
└── README.md
```

