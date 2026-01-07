# Dashboard Notes

## Overview
This Power BI dashboard analyzes a loan dataset and is divided into two pages:
- **Page 1: Portfolio Overview & KPIs**
- **Page 2: Borrower Profile & Loan Purpose Analysis**

The dashboard provides both a **business view of portfolio health** and a **demographic view of borrowers**.

---

## Page 1: Portfolio Overview & KPIs
**Purpose:** Track overall loan portfolio performance and risk.

### Visuals
- **KPI Cards**
  - Total Loan Amount
  - Average Interest Rate
  - Default Rate (% of loans flagged as default)
  - Total Number of Borrowers
  - Average Loan to Income ratio
  - Average Repayment ratio
- **Charts**
  - Number of loan by Month
  - Number of loan by Grade
  - Number of loan by term

### Notes
- KPIs are positioned at the top for immediate visibility.
- Outliers in loan amount are handled separately to avoid skewing visuals.

---

## Page 2: Borrower Profile & Loan Purpose Analysis
**Purpose:** Understand borrower demographics and motivations.

### Visuals
- **Income Distribution**
  - Histogram split into Normal vs High Income borrowers.
- **Employment Length**
  - Bar chart showing borrower counts by employment length.
- **Home Ownership vs Grade**
  - 100% stacked bar chart to show proportions across grades.
  - Data labels enabled to ensure small categories (e.g., Grade G) are visible.
- **Loan Purpose Breakdown**
  - Pie chart showing distribution of loan purposes.

### Notes
- Outlier handling ensures income distribution is interpretable.
- Employment length is converted to numeric values for consistency.
- Home ownership chart uses 100% stacked bars to highlight proportions even when counts are small.
- Loan purpose pie chart provides a quick overview of borrower motivations.

---

## Design & Layout
- Consistency:** Slicers aligned on the top across for pages1.
- Clarity:** Data labels enabled where small categories exist.
- Professional polish:** Titles and subtitles added to each page:
  - Page 1 → *Loan Portfolio Overview & KPIs*
  - Page 2 → *Borrower Profile & Loan Purpose Analysis*

---

## Data Flow
- **Raw Data:** Stored in `/data/raw/loan_data_raw.csv`.
- **Processed Data:** Cleaned and feature‑engineered dataset in `/data/processed/loan_data_dashboard.csv`.
- **Power BI Source:** Dashboard connects to the processed dataset.

---

## Future Enhancements
- Add **Page 3: Risk & Performance** (default trends, scatter plots of loan amount vs interest rate).
- Integrate regression modeling results (predicting interest rates or default probability).
- Improve interactivity with drill‑through pages for borrower segments.