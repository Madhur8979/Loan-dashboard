import pandas as pd
import numpy as np


PERCENT = ["int_rate", "revol_util"]
DATE_LC = ["issue_d", "last_pymnt_d", "next_pymnt_d", "last_credit_pull_d", "earliest_cr_line"]


def parse_percent(series: pd.Series) -> pd.Series:
    """Convert things like '12.3%' or '12.3' to a float fraction (0.123).

    Accepts numeric input too. Returns a float series with NaN for missing/non-parseable.
    """
    if series is None:
        return series
    s = series.astype(str).str.strip().replace({"": np.nan, "nan": np.nan, "None": np.nan})
    # remove percent sign
    s = s.str.replace("%", "", regex=False)
    # coerce to numeric
    return pd.to_numeric(s, errors="coerce") / 100.0


def to_month_date(series: pd.Series, default_year: int = 2025) -> pd.Series:
    """Parse month-day strings like '14-Jul' or full dates.

    If the string contains a 4-digit year it's parsed directly; otherwise we append default_year.
    """
    if series is None:
        return series

    # If already datetime dtype, coerce and return
    if pd.api.types.is_datetime64_any_dtype(series):
        return pd.to_datetime(series, errors="coerce")

    s_str = series.astype(str).str.strip()
    null_mask = s_str.isin(["nan", "None", "NoneType", "<NA>"]) | series.isna()
    has_year = s_str.str.contains(r"\b\d{4}\b", regex=True, na=False)

    res = pd.Series(pd.NaT, index=series.index)

    # Parse values that already contain a year
    if has_year.any():
        res.loc[has_year] = pd.to_datetime(s_str[has_year], errors="coerce")

    # For the rest, append the default year and try parsing with a common format first
    to_parse_mask = (~has_year) & (~null_mask)
    if to_parse_mask.any():
        appended = s_str[to_parse_mask].str.upper() + f"-{default_year}"
        parsed = pd.to_datetime(appended, format="%d-%b-%Y", errors="coerce")
        parsed = parsed.fillna(pd.to_datetime(appended, errors="coerce"))
        res.loc[to_parse_mask] = parsed

    return res


def parse_emp_length(series: pd.Series) -> pd.Series:
    """Normalize employment length strings like '10+ years', '< 1 year', 'n/a' to numeric years.

    Returns float years with NaN where unknown.
    """
    if series is None:
        return series
    s = series.astype(str).str.strip().str.upper().replace({"N/A": None, "NONE": None})
    # handle '< 1 YEAR' -> 0
    s = s.replace({"< 1 YEAR": "0", "<1 YEAR": "0", "<1": "0"})
    # remove 'YEARS', 'YEAR', '+' and any non-digit
    s = s.str.replace(r"\+", "", regex=True)
    s = s.str.replace(r"YEARS?", "", regex=True)
    s = s.str.replace(r"[^0-9\.\-]", "", regex=True)
    return pd.to_numeric(s, errors="coerce").astype("float")


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Clean dataframe: parse percents, dates, normalize emp_length, coerce numerics, and impute.

    Key fixes:
    - parse and coerce `revol_util` as a percent
    - robustly parse `emp_length` and fill missing with mode/median
    - avoid overwriting whole columns with incorrect mappings
    """
    if df is None:
        return None

    df = df.copy()

    # Drop junk columns
    df = df.drop(columns=[c for c in df.columns if c.startswith("Unnamed")], errors="ignore")

    # Parse percent-like columns first so they become numeric
    for col in PERCENT:
        if col in df.columns:
            df[col] = parse_percent(df[col])

    # Parse date columns
    for col in DATE_LC:
        if col in df.columns:
            df[col] = to_month_date(df[col])

    # Normalize employment length
    if "emp_length" in df.columns:
        df["emp_length"] = parse_emp_length(df["emp_length"])

    # Coerce clearly numeric columns to numeric
    # First, numeric dtypes already present
    for col in df.select_dtypes(include=["float64", "int64"]).columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Attempt to convert object/string columns that are numeric-like
    for col in df.select_dtypes(include=["object", "string"]).columns:
        sample = df[col].dropna().astype(str).head(1000)
        if len(sample) > 0:
            numeric_like = sample.str.match(r"^\s*-?\d+(\.\d+)?\s*$").mean()
        else:
            numeric_like = 0
        if numeric_like > 0.8:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Recompute numeric columns
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()

    # Categorical columns: strip and fill a placeholder
    cat_cols = [c for c in df.select_dtypes(include=["object", "string"]).columns
                if not pd.api.types.is_datetime64_any_dtype(df[c])]
    for col in cat_cols:
        df[col] = df[col].astype("string").str.strip().fillna("Unknown")

    # Impute numeric columns using median when >10% missing (consistent approach)
    for col in num_cols:
        if df[col].isna().mean() > 0.1:
            median = df[col].median()
            if not np.isnan(median):
                df[col] = df[col].fillna(median)

    # Special handling for emp_length: fill missing with mode (preferred), fallback to median
    if "emp_length" in df.columns:
        df["emp_length"] = pd.to_numeric(df["emp_length"], errors="coerce")
        emp = df["emp_length"]
        modes = emp.mode(dropna=True)
        if len(modes) > 0 and not pd.isna(modes.iloc[0]):
            df["emp_length"] = emp.fillna(modes.iloc[0])
        else:
            # no mode available (e.g. all NaN); fallback to median if available
            med = emp.median()
            if not np.isnan(med):
                df["emp_length"] = emp.fillna(med)

    # Ensure revol_util is imputed with its mean specifically (user request)
    if "revol_util" in df.columns:
        revol_mean = pd.to_numeric(df["revol_util"], errors="coerce").mean()
        if not np.isnan(revol_mean):
            df["revol_util"] = df["revol_util"].fillna(revol_mean)

    # Add missing flags for critical dates
    for col in ["issue_d", "earliest_cr_line"]:
        if col in df.columns:
            df[f"missing_{col}"] = df[col].isna().astype(int)

    # Ensure some specific date columns are datetime
    fill_missing_dates = ['last_pymnt_d', 'next_pymnt_d', 'last_credit_pull_d']
    for col in fill_missing_dates:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')

    return df

def remove_inf(df: pd.DataFrame) -> pd.DataFrame:
    """Remove rows with null values from the dataframe."""
    if df is None:
        return None
    inf_list=( x for x in df.select_dtypes(include=[np.number]).columns if np.isinf(df[x]).any())
    for col in inf_list:
        df[col].loc[np.isinf(df[col])] = 1
    return df
    