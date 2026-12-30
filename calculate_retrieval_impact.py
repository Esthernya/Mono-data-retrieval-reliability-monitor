import pandas as pd

# Load classified retrieval dataset
df = pd.read_csv("retrieval_severity_analysis.csv")

# Identify problematic retrieval attempts
problem_df = df[df["severity"].isin(["MEDIUM", "HIGH"])].copy()

# Calculate impact by institution
impact_summary = problem_df.groupby("institution_ref").agg(
    affected_accounts=("account_ref", "nunique"),
    problem_attempts=("attempt_id", "count"),
    high_severity_attempts=(
        "severity",
        lambda x: (x == "HIGH").sum()
    ),
    medium_severity_attempts=(
        "severity",
        lambda x: (x == "MEDIUM").sum()
    )
).reset_index()

# Calculate percentage of high severity attempts
impact_summary["high_severity_pct"] = (
    impact_summary["high_severity_attempts"]
    / impact_summary["problem_attempts"] * 100
).round(2)

# Display results
print("\nRETRIEVAL IMPACT BY INSTITUTION")

print(
    impact_summary.sort_values(
        by="problem_attempts",
        ascending=False
    ).to_string(index=False)
)

# Save impact report
impact_summary.to_csv(
    "institution_retrieval_impact.csv",
    index=False
)

print("\nImpact report saved successfully.")