import pandas as pd
import numpy as np

def engineer(df: pd.DataFrame) -> pd.DataFrame:
    # Loan-to-income ratio
    if {"loan_amnt", "annual_inc"}.issubset(df.columns):
        df["loan_to_income"] = df["loan_amnt"] / df["annual_inc"]

    # Funding ratio
    if {"funded_amnt", "loan_amnt"}.issubset(df.columns):
        df["funding_ratio"] = df["funded_amnt"] / df["loan_amnt"]

    # Installment burden
    if {"installment", "annual_inc"}.issubset(df.columns):
        df["installment_burden"] = df["installment"] / (df["annual_inc"] / 12.0)




    # Repayment ratio
    if {"total_pymnt", "loan_amnt"}.issubset(df.columns):
        df["repayment_ratio"] = df["total_pymnt"] / df["loan_amnt"]

    # Credit age (safe calculation with mask)
    if {"issue_d", "earliest_cr_line"}.issubset(df.columns):
        mask = df["issue_d"].notna() & df["earliest_cr_line"].notna()
        df.loc[mask, "credit_age_months"] = (
            (df.loc[mask, "issue_d"] - df.loc[mask, "earliest_cr_line"]).dt.days // 30
        ).astype("float")
        df["credit_age_months"]= df["credit_age_months"].clip(lower=0)
    # Flags
    if "dti" in df.columns:
        df["high_dti_flag"] = (df["dti"] > 35).astype("Int64")
    if "delinq_2yrs" in df.columns:
        df["delinq_flag"] = (df["delinq_2yrs"] > 0).astype("Int64")
    if "loan_status" in df.columns:
        df["default_flag"] = df["loan_status"].isin(["Charged Off", "Default"]).astype(int)
    return df