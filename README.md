# Loan Portfolio Dashboard (Power BI)

## Overview
This project analyzes a loan dataset using **Power BI** and **Python**.  
It includes:
- **Page 1: Portfolio Overview & KPIs**
- **Page 2: Borrower Profile & Loan Purpose Analysis**
- Supporting **EDA notebook** and **modular Python scripts** for data cleaning and feature engineering.

The goal is to present a professional, interview‑ready dashboard and a reproducible workflow.

---

## Dashboard

### Pages
- **Page 1 → Portfolio Overview & KPIs**
  - KPI cards: Total Loan Amount, Average Interest Rate, Default Rate, Borrower Count
  - Charts: Loan Amount by Grade, Default Rate by Grade, Loan Amount Trend
- **Page 2 → Borrower Profile & Loan Purpose Analysis**
  - Income Distribution (Normal vs High Income)
  - Employment Length
  - Home Ownership vs Grade (100% stacked bar)
  - Loan Purpose Breakdown (treemap)

### Screenshots
![Portfolio Overview](dashboard/exports/page1_portfolio.png)
![Borrower Profile](dashboard/exports/page2_borrower_profile.png)

---

## Data Flow
- **Raw Data:** `/data/raw/loan_data_raw.csv` (untouched source file)
- **Processed Data:** `/data/processed/loan_data_dashboard.csv` (cleaned + engineered dataset)
- **Power BI Source:** Dashboard connects to processed dataset

---

## Modeling
- **EDA Notebook:** `modeling/notebooks/eda.ipynb`
  - Explores distributions, outliers, and borrower characteristics
  - Visuals: histograms (income, loan amount), box plots, scatter plots
- **Source Code Integration:**
  - `src/data_cleaning.py` → functions for missing values, type corrections, outlier flags
  - `src/feature_engineering.py` → functions for engineered features (income buckets, employment length numeric, purpose encoding)

Future work:
- Regression modeling on loan interest rates and borrower risk
- Additional notebooks for baseline regression, feature engineering, and model comparison

---

## Source Code
- `src/data_cleaning.py` → reusable cleaning functions
- `src/feature_engineering.py` → reusable feature engineering functions

Example usage in notebook:
```python
from src.data_cleaning import clean_dataset
from src.feature_engineering import add_features

df = clean_dataset("data/raw/loan_data_raw.csv")
df = add_features(df)
df.to_csv("data/processed/loan_data_dashboard.csv", index=False)

Project Structure:

loan-dashboard/
├─ data/
│  ├─ raw/                # original dataset
│  └─ processed/          # final gold dataset
├─ dashboard/
│  ├─ pbix/               # Power BI file(s)
│  ├─ exports/            # screenshots of Page 1 & Page 2
│  └─ docs/               # dashboard notes
├─ modeling/
│  └─ notebooks/          # Jupyter notebooks (EDA, later regression)
├─ src/
│  ├─ data_cleaning.py
│  └─ feature_engineering.py
├─ docs/
│  └─ README_assets/      # images for README if needed
├─ requirements.txt
├─ README.md
└─ .gitignore

How to Run:

- Clone the repo:
git clone https://github.com/<your-username>/loan-dashboard.git
cd loan-dashboard
- Install dependencies:
pip install -r requirements.txt
- Open Power BI file
- Explore notebook


Development Notes:
- Main branch kept stable and reproducible
- Feature branches for new pages or modeling experiments
- Clear commit messages for changes
- Large raw data files excluded via .gitignore (only sample data committed)

# Power BI Model Evaluation Dashboard


### 🔹 Version 2 (v2.0)
- Added **Prediction Modeling page**:
  - Extended visuals to show regression modeling outputs
  - Enhanced layout and folder structure for modular organization
  - Improved navigation between pages
- This version highlights **prediction modeling** in one project.



