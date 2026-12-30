
import pandas as pd

# Load dataset
df = pd.read_csv("mono_retrieval_dataset.csv")

# Convert attempted_at into datetime
df["attempted_at"] = pd.to_datetime(df["attempted_at"])

# Extract month
df["month"] = df["attempted_at"].dt.to_period("M").astype(str)

# Identify problem retrievals
problem_statuses = ["PARTIAL", "FAILED", "UNAVAILABLE"]

df["is_problem"] = df["data_status"].isin(problem_statuses)

# Group by institution and month
monthly_summary = (
    df.groupby(["institution_ref", "month"])
    .agg(
        total_attempts=("attempt_id", "count"),
        problem_attempts=("is_problem", "sum")
    )
    .reset_index()
)

# Calculate problem rate
monthly_summary["problem_rate_pct"] = (
    monthly_summary["problem_attempts"]
    / monthly_summary["total_attempts"] * 100
).round(2)

# Display results
print("\nMONTHLY INSTITUTION RELIABILITY TRENDS")
print(monthly_summary.to_string(index=False))

# Save report
monthly_summary.to_csv(
    "monthly_institution_trends.csv",
    index=False
)

print("\nReport saved: monthly_institution_trends.csv")
