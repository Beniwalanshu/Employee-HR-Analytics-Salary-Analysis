import os
import pandas as pd

df = pd.read_csv("data/hr_payroll_attrition_data.csv")

print("=== EMPLOYEE HR & PAYROLL EXECUTIVE SUMMARY ===")
total_emp = len(df)
active_emp = int((df["Attrition"] == "No").sum())
resigned_emp = int((df["Attrition"] == "Yes").sum())
attr_rate = (resigned_emp / total_emp) * 100
total_ctc = df["Annual_CTC_INR"].sum()
avg_ctc = df["Annual_CTC_INR"].mean()
median_ctc = df["Annual_CTC_INR"].median()

print(f"Total Employees      : {total_emp}")
print(f"Active vs Resigned   : {active_emp} Active | {resigned_emp} Resigned ({attr_rate:.2f}% Attrition)")
print(f"Total Annual Payroll : ₹{total_ctc:,.2f} (₹{total_ctc/1e7:.2f} Cr)")
print(f"Mean Annual CTC      : ₹{avg_ctc:,.2f} | Median CTC: ₹{median_ctc:,.2f}")

print("\n=== DEPARTMENTAL PAYROLL & ATTRITION BREAKDOWN ===")
dept_summary = df.groupby("Department").agg(
    Headcount=("Employee_ID", "count"),
    Total_CTC_INR=("Annual_CTC_INR", "sum"),
    Avg_CTC_INR=("Annual_CTC_INR", "mean"),
    Attrition_Rate_Pct=("Attrition", lambda s: (s == "Yes").mean() * 100),
    Avg_Rating=("Performance_Rating", "mean")
).sort_values("Total_CTC_INR", ascending=False)
print(dept_summary.round(2))

print("\n=== GENDER COMPENSATION PARITY BY DEPARTMENT ===")
gender_pay = df.pivot_table(index="Department", columns="Gender", values="Annual_CTC_INR", aggfunc="mean").round(0)
print(gender_pay)

print("\n=== ATTRITION BY YEARS SINCE LAST PROMOTION ===")
promo_attr = df.groupby("Years_Since_Promotion").agg(
    Staff=("Employee_ID", "count"),
    Attrition_Rate_Pct=("Attrition", lambda s: (s == "Yes").mean() * 100)
)
print(promo_attr.round(2))

os.makedirs("reports", exist_ok=True)
dept_summary.reset_index().to_csv("reports/department_payroll_summary.csv", index=False)
print("\nSaved departmental summary to reports/department_payroll_summary.csv")
