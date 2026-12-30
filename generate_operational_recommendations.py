import pandas as pd

# Load institution impact report
df = pd.read_csv("institution_retrieval_impact.csv")


# Generate operational recommendations
def recommend_action(row):

    if row["high_severity_pct"] >= 55:
        return (
            "Investigate recurring FAILED and UNAVAILABLE "
            "retrieval attempts. Review possible causes."
        )

    elif row["problem_attempts"] >= 500:
        return (
            "Review high retrieval problem volume. "
            "Prioritise affected accounts and coordinate follow-up."
        )

    else:
        return (
            "Continue monitoring retrieval patterns "
            "and review recurring incomplete attempts."
        )


# Assign operational priority
def assign_priority(row):

    if (
        row["high_severity_pct"] >= 55
        or row["problem_attempts"] >= 500
    ):
        return "HIGH"

    return "MEDIUM"


# Apply recommendation rules
df["operational_priority"] = df.apply(
    assign_priority,
    axis=1
)

df["recommended_action"] = df.apply(
    recommend_action,
    axis=1
)


# Display recommendations
print("\nOPERATIONAL RECOMMENDATIONS")

print(
    df[
        [
            "institution_ref",
            "problem_attempts",
            "high_severity_pct",
            "operational_priority",
            "recommended_action"
        ]
    ].to_string(index=False)
)


# Save recommendations
df.to_csv(
    "institution_operational_recommendations.csv",
    index=False
)

print("\nOperational recommendations saved successfully.")