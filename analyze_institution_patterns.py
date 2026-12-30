
import pandas as pd

# 1. Load dataset
df = pd.read_csv("mono_retrieval_dataset.csv")

df["attempted_at"] = pd.to_datetime(df["attempted_at"])

# 2. Select unsuccessful or incomplete retrievals
problem_statuses = ["FAILED", "PARTIAL", "UNAVAILABLE"]

problems = df[
    df["data_status"].isin(problem_statuses)
].copy()

# 3. Sort by institution and time
problems = problems.sort_values(
    ["institution_ref", "attempted_at"]
)

institution_alerts = []

# 4. Analyse each institution
for institution, group in problems.groupby("institution_ref"):

    group = group.reset_index(drop=True)

    i = 0

    while i < len(group):

        # Use the first attempt as the start of a 60-minute window
        start_time = group.loc[i, "attempted_at"]

        end_time = start_time + pd.Timedelta(minutes=60)

        window = group[
            (group["attempted_at"] >= start_time) &
            (group["attempted_at"] <= end_time)
        ]

        # Count distinct affected accounts
        affected_accounts = window["account_ref"].nunique()

        if affected_accounts >= 4:
            priority = "HIGH"

        elif affected_accounts >= 2:
            priority = "MEDIUM"

        else:
            priority = None

        # Save qualifying institution patterns
        if priority:

            institution_alerts.append({
                "institution_ref": institution,
                "window_start": start_time,
                "window_end": window["attempted_at"].max(),
                "affected_accounts": affected_accounts,
                "total_problem_attempts": len(window),
                "priority": priority
            })

        # Move past the records already included in this window
        i += len(window)


# 5. Generate report
alerts_df = pd.DataFrame(institution_alerts)

if not alerts_df.empty:

    alerts_df = alerts_df.sort_values(
        ["priority", "affected_accounts"],
        ascending=[True, False]
    )

    print("\nINSTITUTION-LEVEL RETRIEVAL ALERTS")

    print(alerts_df.to_string(index=False))

    print("\nINSTITUTION ALERT SUMMARY")

    print("Total alerts:", len(alerts_df))

    print("\nPriority breakdown:")

    print(alerts_df["priority"].value_counts())

    alerts_df.to_csv(
        "institution_retrieval_alerts.csv",
        index=False
    )

    print("\nInstitution report saved successfully.")

else:

    print("No wider institution patterns detected.")
