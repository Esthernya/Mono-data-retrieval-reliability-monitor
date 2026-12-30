import pandas as pd

# Load the existing dataset
df = pd.read_csv("mono_retrieval_dataset.csv")

# Define retrieval severity rules
def classify_severity(status):

    if status == "AVAILABLE":
        return "NO ISSUE"

    elif status == "PARTIAL":
        return "MEDIUM"

    elif status in ["FAILED", "UNAVAILABLE"]:
        return "HIGH"

    else:
        return "UNKNOWN"


# Apply classification to every retrieval attempt
df["severity"] = df["data_status"].apply(classify_severity)


# Display overall severity distribution
print("\nRETRIEVAL SEVERITY DISTRIBUTION")

severity_summary = df["severity"].value_counts()

print(severity_summary)


# Display severity distribution by institution
print("\nSEVERITY BY INSTITUTION")

institution_summary = pd.crosstab(
    df["institution_ref"],
    df["severity"]
)

print(institution_summary)


# Save classified dataset
df.to_csv("retrieval_severity_analysis.csv", index=False)

print("\nClassified dataset saved successfully.")