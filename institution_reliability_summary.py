
import pandas as pd

# Load the complete retrieval dataset
df = pd.read_csv("mono_retrieval_dataset.csv")

# Load the institution alert report
alerts = pd.read_csv("institution_retrieval_alerts.csv")

# Count total and problem retrieval attempts per institution
problem_statuses = ["FAILED", "PARTIAL", "UNAVAILABLE"]

summary = (
    df.groupby("institution_ref")
    .agg(
        total_attempts=("attempt_id", "count"),
        problem_attempts=(
            "data_status",
            lambda x: x.isin(problem_statuses).sum()
        ),
        accounts=("account_ref", "nunique")
    )
    .reset_index()
)

# Calculate problem retrieval percentage
summary["problem_rate_pct"] = (
    summary["problem_attempts"] /
    summary["total_attempts"] * 100
).round(2)

# Count alerts by institution
alert_summary = (
    alerts.groupby("institution_ref")
    .agg(
        total_alerts=("priority", "count"),
        high_alerts=("priority", lambda x: (x == "HIGH").sum()),
        medium_alerts=("priority", lambda x: (x == "MEDIUM").sum())
    )
    .reset_index()
)

# Combine both reports
final_summary = summary.merge(
    alert_summary,
    on="institution_ref",
    how="left"
)

print("\nINSTITUTION RELIABILITY SUMMARY")
print(
    final_summary.sort_values(
        "problem_rate_pct",
        ascending=False
    ).to_string(index=False)
)

# Save the results
final_summary.to_csv(
    "institution_reliability_summary.csv",
    index=False
)

print("\nReport saved: institution_reliability_summary.csv")
