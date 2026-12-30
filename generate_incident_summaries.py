import pandas as pd

# Load operational recommendations
df = pd.read_csv("institution_operational_recommendations.csv")

summaries = []

for _, row in df.iterrows():

    summary = f"""
INSTITUTION RETRIEVAL SUMMARY
--------------------------------
Institution: {row['institution_ref']}

Affected Accounts: {row['affected_accounts']}

Problematic Retrieval Attempts: {row['problem_attempts']}

High Severity Share of Problem Attempts: {row['high_severity_pct']}%

Operational Priority: {row['operational_priority']}

Recommended Action:
{row['recommended_action']}
--------------------------------
"""

    summaries.append(summary)

print("\nGENERATED INSTITUTION SUMMARIES")

for summary in summaries:
    print(summary)

with open(
    "institution_incident_summaries.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("\n".join(summaries))

print("\nInstitution summaries saved successfully.")