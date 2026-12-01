# Power BI Dashboard Guide

1. Open Power BI Desktop → Get Data → Text/CSV → select `data/sample_invoices.csv`.
2. In Power Query, set invoice_date, received_date, due_date and payment_date to Date; amounts to Decimal Number. Close & Apply.
3. Create these calculated columns (table name assumed `sample_invoices`):

```DAX
Invoice Total = sample_invoices[taxable_amount_inr] + sample_invoices[gst_amount_inr]
Outstanding Amount = IF(sample_invoices[status] = "Paid", 0, sample_invoices[Invoice Total])
Days Past Due =
IF(sample_invoices[status] = "Paid" || sample_invoices[due_date] >= DATE(2026,12,1),
   0, DATEDIFF(sample_invoices[due_date], DATE(2026,12,1), DAY))
Ageing Bucket =
SWITCH(TRUE(),
 sample_invoices[status] = "Paid", "Paid",
 sample_invoices[Days Past Due] = 0, "Not Due",
 sample_invoices[Days Past Due] <= 30, "1-30 Days",
 sample_invoices[Days Past Due] <= 60, "31-60 Days",
 sample_invoices[Days Past Due] <= 90, "61-90 Days",
 "90+ Days")
```

4. Create measures:

```DAX
Invoice Count = COUNTROWS(sample_invoices)
Total Invoice Value = SUM(sample_invoices[Invoice Total])
Paid Value = CALCULATE([Total Invoice Value], sample_invoices[status] = "Paid")
Outstanding Value = SUM(sample_invoices[Outstanding Amount])
Overdue Value =
CALCULATE([Outstanding Value], sample_invoices[due_date] < DATE(2026,12,1))
On Hold Count = CALCULATE([Invoice Count], sample_invoices[status] = "On Hold")
```

5. Suggested one-page layout:
- KPI cards: Total Invoice Value, Paid Value, Outstanding Value, Overdue Value, Invoice Count.
- Donut: invoice count by status.
- Bar chart: outstanding amount by vendor.
- Column chart: outstanding by ageing bucket.
- Detail table: invoice ID, vendor, invoice date, due date, invoice total, status, days past due, GRN.
- Slicers: vendor, category, status and invoice date.

6. Validate totals against the CSV and confirm paid invoices have zero outstanding.
7. Save as `powerbi/FinanceP2P_Dashboard.pbix`; optionally add a screenshot under `powerbi/screenshots/`.

The reporting date is fixed at 1 December 2026 to keep Python, SQL and Power BI aligned. Update it in all three places when refreshing the sample.
