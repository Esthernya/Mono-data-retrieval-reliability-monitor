
import pandas as pd

# Load the synthetic retrieval dataset
df = pd.read_csv("mono_retrieval_dataset.csv")

# Create a summary by institution and retrieval status
status_summary = pd.crosstab(
    df["institution_ref"],
    df["data_status"]
)

# Calculate total attempts per institution
status_summary["total_attempts"] = status_summary.sum(axis=1)

# Calculate the percentage of each status
for status in ["PARTIAL", "FAILED", "UNAVAILABLE"]:
    status_summary[f"{status.lower()}_rate_pct"] = (
        status_summary[status] / status_summary["total_attempts"] * 100
    ).round(2)

# Calculate combined problem attempts
status_summary["total_problem_attempts"] = (
    status_summary["PARTIAL"]
    + status_summary["FAILED"]
    + status_summary["UNAVAILABLE"]
)

# Sort by complete failures
status_summary = status_summary.sort_values(
    "FAILED",
    ascending=False
)

print("\nINSTITUTION STATUS BREAKDOWN")
print(status_summary.to_string())

# Save the report
status_summary.to_csv("institution_status_breakdown.csv")

print("\nReport saved: institution_status_breakdown.csv")
