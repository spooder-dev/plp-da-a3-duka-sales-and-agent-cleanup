# PLP Data Analysis Assignment 3

## Repository

plp-da-a3-duka-sales-and-agent-cleanup

---

## Overview

This repository contains two data analysis engagements completed using Python, pandas and Excel.

### Engagement 1 – Duka Electronics

Sales data for January to June 2026 was explored to identify revenue trends, branch performance, product performance and sales channel insights. Derived columns were created, business questions were answered and an executive summary was prepared for management.

### Engagement 2 – Mobile Money Agent Network

Transaction data was audited, cleaned and validated before analysis. Duplicate transactions were removed, transaction types were standardised, missing values were handled, outliers were flagged and the cleaned transactions were merged with the agent register before summary tables were produced.

---

## Regenerating the Data

Run:

```bash
python generate_data.py
```

This generates:

- duka_sales.csv
- agents.csv
- agent_transactions.csv

---

## Running the Notebooks

Run the notebooks in the following order:

1. duka_sales_exploration.ipynb
2. agent_cleanup.ipynb

---

## Duka Executive Summary

*(Paste the exact Executive Summary you wrote in Task 9 here.)*

---

## Agent Data Cleaning Summary

| Stage | Rows |
|--------|-----:|
| Original transactions | 612 |
| Cleaned transactions | 601 |

A total of **11 duplicate transactions** were removed during data cleaning while retaining all valid transactions.

---

## Libraries Used

- pandas
- numpy
