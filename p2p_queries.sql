-- Load data/sample_invoices.csv into PostgreSQL table: invoices
CREATE TABLE IF NOT EXISTS invoices (
 invoice_id TEXT PRIMARY KEY, invoice_date DATE, received_date DATE, due_date DATE,
 payment_date DATE, vendor_id TEXT, vendor_name TEXT, category TEXT,
 taxable_amount_inr NUMERIC(14,2), gst_rate NUMERIC(5,2), gst_amount_inr NUMERIC(14,2),
 status TEXT, po_number TEXT, grn_number TEXT
);

-- AP totals by status
SELECT status, COUNT(*) AS invoice_count,
 SUM(taxable_amount_inr + gst_amount_inr) AS invoice_value_inr
FROM invoices GROUP BY status ORDER BY invoice_value_inr DESC;

-- Vendor-wise outstanding
SELECT vendor_id, vendor_name,
 SUM(taxable_amount_inr + gst_amount_inr) AS outstanding_inr
FROM invoices WHERE status <> 'Paid'
GROUP BY vendor_id, vendor_name ORDER BY outstanding_inr DESC;

-- Overdue invoices at 1 Dec 2026
SELECT invoice_id, vendor_name, due_date,
 taxable_amount_inr + gst_amount_inr AS invoice_total_inr,
 DATE '2026-12-01' - due_date AS days_past_due
FROM invoices WHERE status <> 'Paid' AND due_date < DATE '2026-12-01'
ORDER BY days_past_due DESC;

-- Missing GRN references (basic exception flag)
SELECT invoice_id, vendor_name, po_number, grn_number, status
FROM invoices WHERE po_number IS NOT NULL AND COALESCE(grn_number,'') = '';

-- Monthly payment trend
SELECT DATE_TRUNC('month', payment_date)::date AS payment_month,
 COUNT(*) AS invoices_paid,
 SUM(taxable_amount_inr + gst_amount_inr) AS paid_amount_inr
FROM invoices WHERE payment_date IS NOT NULL
GROUP BY 1 ORDER BY 1;
