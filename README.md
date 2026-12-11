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

Nairobi generated the highest branch revenue with KES 26,106,100 from 376 orders, while Eldoret recorded the lowest revenue with KES 8,844,200 from 117 orders.
Laptops generated the highest product revenue at KES 41,535,000, while Tablets sold the most units with 691 units, showing that higher-priced products can generate more revenue despite lower sales volumes.
Weekday sales accounted for 723 orders and KES 51,856,200 in revenue, compared with 277 weekend orders generating KES 19,936,300, although the average order values were very similar.
April was the best-performing month with KES 13,518,300 in revenue, while June recorded the lowest revenue of KES 10,903,400, representing a 23.98% difference between the two months.
A total of 83 Premium online orders from Nairobi and Mombasa generated KES 10,218,000 in revenue, and the branch revenue totals calculated in Excel matched the results produced in pandas.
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
