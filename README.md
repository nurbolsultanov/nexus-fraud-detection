# Nexus Payments — Fraud Detection Dashboard

## Project Overview

Transaction fraud pattern analysis for **Nexus Payments**, a mid-size payment processor handling ~500K transactions annually. In Q2 2024, fraud losses grew 31%. This project identifies high-risk channels, merchant categories, time windows, and geographic concentrations to support fraud prevention decisions.

**Data scope:** 50,000 transactions | Jan 2023 – Dec 2024 | $5.6M total volume | $456K fraud losses

## Live Dashboard

![Dashboard Overview](dashboard/screenshots/dashboard_overview.png)
[**→ View on Tableau Public**](https://public.tableau.com/app/profile/nurbol.sultanov/viz/NexusPaymentsFraudDetectionDashboard/NexusFraudDetection)

## Key Findings

- **Overall fraud rate: 4.7%** — ATM channel highest at 7.1%, POS lowest at 3.5%
- **Electronics** is highest-risk merchant category at 7.9% fraud rate
- **Night hours (0–5AM)** show 2.8x higher fraud rate than daytime
- **Online channel** fraud rate 57% higher than POS
- **$1K+ transactions** carry disproportionately high fraud concentration
- Monthly fraud rate shows upward trend through Q3–Q4 2024

## Stack

- **Python** (pandas, NumPy)
- **SQL** (SQLite)
- **Tableau Public** ([Live Dashboard →](https://public.tableau.com/app/profile/nurbol.sultanov/viz/NexusPaymentsFraudDetectionDashboard/NexusFraudDetection))

## Repository Structure

```
├── data/
│   ├── raw/              # transactions.csv
│   ├── processed/        # aggregated CSVs for Tableau
│   └── sql/              # analysis queries
├── notebooks/
│   └── analysis.py       # full analysis pipeline
├── src/
│   └── generate_data.py
└── dashboard/
└── screenshots/
```

## Author

Nurbol Sultanov — Data Analyst  
[LinkedIn](https://www.linkedin.com/in/nurbolsultanov/) · [GitHub](https://github.com/nurbolsultanov)