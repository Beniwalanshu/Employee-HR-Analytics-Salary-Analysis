# Employee HR Analytics & Salary Analysis

Comprehensive **Excel & Python HR Compensation Analytics** project evaluating **450 corporate employees**, **₹51.21 Crore annual payroll**, Indian salary structure components (Basic, HRA, Performance Bonus), gender pay parity, and attrition drivers.

---

## Executive HR & Compensation Summary

| Metric | Value | Workforce & Payroll Insight |
| :--- | :--- | :--- |
| **Total Workforce Analyzed** | **450 Employees** | Across 6 corporate departments & 6 metro offices |
| **Active vs. Resigned Staff** | **404 Active / 46 Resigned** | Overall annual attrition rate stands at **10.22%** |
| **Total Annual Payroll (CTC)** | **₹512,130,000 (₹51.21 Cr)** | Structured into 45% Basic, 18% HRA & Performance Bonus |
| **Mean Annual Compensation** | **₹1,138,067 (₹11.38 L)** | Scales linearly with domain experience (`+₹0.63L / yr`) |
| **Highest Payroll Department** | **Engineering & IT (₹17.59 Cr)** | Accounts for the largest share of talent investment |
| **Primary Attrition Trigger** | **Promotion Stagnation (3+ Yrs)** | Employees without promotion for 3+ years show 2x turnover |

---

## Visual Compensation & Attrition Insights

### 1. Departmental Annual Payroll & Average CTC
![Department Payroll and Avg CTC](images/department_payroll_and_avg_ctc.png)

### 2. Annual CTC Progression by Experience & Department
![Experience vs Salary Progression](images/experience_vs_salary_progression.png)

### 3. Attrition Drivers: Promotion Stagnation & Salary Bands
![Attrition Drivers Analysis](images/attrition_drivers_analysis.png)

### 4. Gender Pay Parity & Work Model Distribution
![Gender Parity and Work Mode](images/gender_parity_and_work_mode.png)

---

## Excel Workbook Highlights (`reports/Employee_HR_Payroll_Dashboard.xlsx`)

* **Sheet 1 — HR Executive Dashboard:** Dynamic KPI summary (`COUNTA`, `COUNTIF`, `SUM`, `AVERAGE`), Department Payroll & Attrition scorecard (`SUMIF`, `COUNTIFS`), Salary Band breakdown, and embedded Bar & Pie charts.
* **Sheet 2 — Payroll Data:** Clean, filter-enabled 450-row dataset containing complete Indian CTC breakup (`Basic_Pay_INR`, `HRA_INR`, `Performance_Bonus_INR`, `Monthly_Gross_INR`).

---

## Project Structure

```text
Employee-HR-Analytics-Salary-Analysis/
├── data/
│   └── hr_payroll_attrition_data.csv          # 450 employee payroll & attrition records
├── images/
│   ├── department_payroll_and_avg_ctc.png     # Department total & average CTC chart
│   ├── experience_vs_salary_progression.png   # Experience vs CTC scatter & trendline
│   ├── attrition_drivers_analysis.png         # Promotion stagnation & salary band attrition
│   └── gender_parity_and_work_mode.png        # Gender compensation parity & work mode
├── reports/
│   └── Employee_HR_Payroll_Dashboard.xlsx     # Multi-sheet Excel payroll dashboard
├── scripts/
│   └── hr_payroll_analysis.py                 # Python HR & compensation analytics script
└── README.md                                  # Executive summary & visual report
```

---

## How to Run Locally

1. **Run the Python HR & Payroll Analytics Script:**
   ```bash
   python scripts/hr_payroll_analysis.py
   ```
2. **Explore the Excel Dashboard:**
   Open `reports/Employee_HR_Payroll_Dashboard.xlsx` in Microsoft Excel to view dynamic formulas and charts.
