# End-to-End Data Analyst Capstone Project

**Tools:** Excel, SQL, Python (Pandas/Matplotlib), Power BI  
**Course scope:** Weeks 1–4  
**Primary capstone dataset:** Global Superstore 2016

## Weekly project mapping
- **Week 1 — Excel & Data Fundamentals:** 700-row financial sample; cleaned data, product/segment/year/country summaries and Excel dashboard.
- **Week 2 — SQL for Data Analysis:** 200-row sales dataset; KPI, top-customer, category, region, CASE and subquery SQL examples.
- **Week 3 — Python & Data Wrangling:** fitness CSV; date cleanup, missing-value handling, filtering and derived metric. A separate Superstore analysis script supports the capstone.
- **Week 4 — Data Visualization & Capstone:** Global Superstore Orders/Returns/People; Python analysis, SQL queries, Excel dashboard and Power BI DAX/build guide.

## Verified capstone KPIs
| Metric | Result |
|---|---:|
| Total sales | 12,642,501.91 |
| Total profit | 1,467,457.29 |
| Distinct orders | 25,728 |
| Unique customers | 17,415 |
| Profit margin | 11.6% |
| Distinct returned order IDs | 1,079 |

Sales/profit are shown in source currency units; no currency is assumed. Technology is the largest category by both sales and profit. Western Europe is the highest-sales region.

## Structure
- `data/raw/` — original supplied files
- `data/processed/` — cleaned and import-ready data
- `excel/` — Week 1 dashboard workbook
- `python/` — reproducible cleaning and analysis scripts
- `sql/` — Week 2 and capstone SQL
- `power_bi/` — DAX measures and dashboard build guide
- `images/` — analysis charts
- `reports/` — PDF explanation report

## Run Python
```bash
python -m pip install -r python/requirements.txt
python python/01_clean_fitness_data.py
python python/02_superstore_analysis.py
```

## SQL
Import `data/processed/sql_sales_200.csv` as `sales_orders` and run `sql/week2_sales_analysis.sql`. Import `data/processed/superstore_orders_clean.csv` as `orders` for the capstone SQL. Adjust identifier quoting for your database dialect if needed.

## Power BI
Follow `power_bi/DASHBOARD_BUILD_GUIDE.md`; create measures from `power_bi/measures.dax`. The `.pbix` must be saved from Power BI Desktop; this repository includes the source data and build assets, not a native PBIX file.

## Data quality notes
- Week 1 financial sample: 700 rows; 53 missing Discount Band values labeled `No Discount` in the analysis copy.
- Week 2 sales dataset: 200 rows.
- Week 3 fitness CSV: 32 source rows, one missing/unparseable date and two missing Calories values. Calories are median-imputed and the unparseable-date row is excluded.
- Global Superstore: 51,290 source Orders rows covering 2012–2015. Missing Postal Code values are retained as missing, not fabricated.
- Weekly datasets are distinct assignments and are not artificially merged.

The Week 4 course brief requests code in a GitHub repository and a demo recording or PDF explanation report. This repository includes the code and PDF report.
