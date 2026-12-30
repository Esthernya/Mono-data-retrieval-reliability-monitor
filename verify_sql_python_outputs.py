
import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent

all_passed = True

# 1. Verify institution reliability summary
python_df = pd.read_csv(folder / "institution_reliability_summary.csv")
sql_df = pd.read_csv(folder / "sql_institution_reliability_summary.csv")

columns = ["institution_ref", "total_attempts", "problem_attempts"]

python_check = python_df[columns].sort_values("institution_ref").reset_index(drop=True)
sql_check = sql_df[columns].sort_values("institution_ref").reset_index(drop=True)

print("\nINSTITUTION RELIABILITY SUMMARY")
if python_check.equals(sql_check):
    print("PASS")
else:
    print("FAIL")
    all_passed = False

# 2. Verify monthly institution trends
python_df = pd.read_csv(folder / "monthly_institution_trends.csv")
sql_df = pd.read_csv(folder / "sql_monthly_institution_trends.csv")

columns = ["institution_ref", "month", "total_attempts", "problem_attempts"]

python_check = python_df[columns].sort_values(
    ["institution_ref", "month"]
).reset_index(drop=True)

sql_check = sql_df[columns].sort_values(
    ["institution_ref", "month"]
).reset_index(drop=True)

print("\nMONTHLY INSTITUTION TRENDS")
if python_check.equals(sql_check):
    print("PASS")
else:
    print("FAIL")
    all_passed = False

# 3. Convert SQL status breakdown from long to wide format
python_df = pd.read_csv(folder / "institution_status_breakdown.csv")
sql_df = pd.read_csv(folder / "sql_institution_status_breakdown.csv")

sql_wide = sql_df.pivot(
    index="institution_ref",
    columns="data_status",
    values="total_attempts"
).fillna(0).reset_index()

sql_wide.columns.name = None

python_columns = [
    "institution_ref",
    "AVAILABLE",
    "FAILED",
    "PARTIAL",
    "UNAVAILABLE",
    "total_attempts"
]

sql_wide["total_attempts"] = sql_wide[
    ["AVAILABLE", "FAILED", "PARTIAL", "UNAVAILABLE"]
].sum(axis=1)

python_check = python_df[python_columns].sort_values(
    "institution_ref"
).reset_index(drop=True)

sql_check = sql_wide[python_columns].sort_values(
    "institution_ref"
).reset_index(drop=True)

print("\nINSTITUTION STATUS BREAKDOWN")
if python_check.equals(sql_check):
    print("PASS")
else:
    print("FAIL")
    all_passed = False

# Final result
print("\n========== FINAL VERIFICATION ==========")

if all_passed:
    print("ALL THREE SQL OUTPUTS MATCH PYTHON.")
else:
    print("SOME CHECKS FAILED. REVIEW THE OUTPUT ABOVE.")
