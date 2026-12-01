# Finance & P2P Analytics Dashboard

A compact portfolio project demonstrating Accounts Payable (AP) and Procure-to-Pay (P2P) analysis using **Python, SQL and Power BI**.

> **Data notice:** Supplier names, invoice references and amounts are fictional sample data created for demonstration. They are not real employer, client or supplier records.

## Business objective
Provide finance teams visibility into invoice volumes, payment status, vendor exposure, overdue liabilities, ageing and basic invoice exceptions.

## Features
- Invoice register with PO and GRN references
- Invoice totals including GST
- Paid, pending and on-hold status
- Vendor-wise outstanding balances
- Overdue amount and ageing buckets
- Basic missing-GRN exception indicator
- Monthly payment trend

## Technology
Python (pandas), PostgreSQL-compatible SQL, Power BI Desktop.

## Repository structure
```text
FinanceP2P-Analytics/
├── data/sample_invoices.csv
├── python/invoice_analysis.py
├── sql/p2p_queries.sql
├── powerbi/POWER_BI_GUIDE.md
├── reports/
├── requirements.txt
├── .gitignore
└── README.md
```

## Run Python
Python 3.10+ recommended.
```bash
pip install -r requirements.txt
python python/invoice_analysis.py
```
The script prints KPIs and creates `reports/invoice_analysis_output.csv`. Reporting cut-off is 1 December 2026; change `AS_OF_DATE` in the script to analyse another date.

## SQL
Create a PostgreSQL database, import `data/sample_invoices.csv` into a table named `invoices`, then run `sql/p2p_queries.sql`.

## Power BI
Follow [`powerbi/POWER_BI_GUIDE.md`](powerbi/POWER_BI_GUIDE.md) to build the dashboard and save the finished report as `powerbi/FinanceP2P_Dashboard.pbix`.

## Definitions and limitations
- Invoice total = taxable amount + GST amount.
- Outstanding = invoice total for invoices whose status is not Paid.
- Overdue = outstanding invoice with due date earlier than the reporting cut-off.
- GRN missing is a basic reference check only; it is not full three-way matching. Full validation requires line-level PO, receipt and invoice quantities/prices.
- This is a demonstration project, not a production accounting system. It does not connect to SAP or execute payments.

## Author
**Praveen Kumar**  
GitHub: https://github.com/KPraveen4422  
LinkedIn: https://www.linkedin.com/in/praveen-kumar-64528313
