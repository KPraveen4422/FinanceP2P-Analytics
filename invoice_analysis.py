from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AS_OF_DATE = pd.Timestamp("2026-12-01")  # Change for a different reporting cut-off.

df = pd.read_csv(ROOT / "data/sample_invoices.csv",
                 parse_dates=["invoice_date", "received_date", "due_date", "payment_date"])
df["invoice_total_inr"] = df["taxable_amount_inr"] + df["gst_amount_inr"]
df["outstanding_inr"] = df["invoice_total_inr"].where(df["status"] != "Paid", 0)
df["days_past_due"] = (AS_OF_DATE - df["due_date"]).dt.days.clip(lower=0)
df.loc[df["status"] == "Paid", "days_past_due"] = 0
df["ageing_bucket"] = pd.cut(df["days_past_due"],
    bins=[-1, 0, 30, 60, 90, float("inf")],
    labels=["Not Due", "1-30 Days", "31-60 Days", "61-90 Days", "90+ Days"])
df["grn_check"] = df["grn_number"].fillna("").ne("").map({True:"GRN Available",False:"GRN Missing"})

print("FINANCE & P2P ANALYTICS | Reporting date:", AS_OF_DATE.date())
print("Invoice count:", len(df))
print(f"Invoice value: ₹{df.invoice_total_inr.sum():,.2f}")
print(f"Paid value: ₹{df.loc[df.status == 'Paid','invoice_total_inr'].sum():,.2f}")
print(f"Outstanding: ₹{df.outstanding_inr.sum():,.2f}")
print(f"Overdue: ₹{df.loc[(df.status != 'Paid') & (df.due_date < AS_OF_DATE),'outstanding_inr'].sum():,.2f}")
print("\\nOutstanding by vendor:")
print(df.groupby("vendor_name")["outstanding_inr"].sum().sort_values(ascending=False))
print("\\nAgeing:")
print(df.groupby("ageing_bucket", observed=False)["outstanding_inr"].sum())
out = ROOT / "reports"
out.mkdir(exist_ok=True)
df.to_csv(out / "invoice_analysis_output.csv", index=False)
print("\\nDetailed output saved to reports/invoice_analysis_output.csv")
