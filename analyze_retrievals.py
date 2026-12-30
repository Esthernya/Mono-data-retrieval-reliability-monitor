
import pandas as pd

# 1. Load dataset
df = pd.read_csv("mono_retrieval_dataset.csv")

df["attempted_at"] = pd.to_datetime(df["attempted_at"])

# 2. Select problem retrievals
problem_statuses = ["FAILED", "PARTIAL", "UNAVAILABLE"]

problems = df[
    df["data_status"].isin(problem_statuses)
].copy()

problems = problems.sort_values(
    ["account_ref", "attempted_at"]
)

alerts = []

# 3. Analyse each account
for account, group in problems.groupby("account_ref"):

    group = group.reset_index(drop=True)

    candidates = []

    # Examine every attempt against the previous 60 minutes
    for i in range(len(group)):

        current_time = group.loc[i, "attempted_at"]

        window_start = current_time - pd.Timedelta(minutes=60)

        window = group[
            (group["attempted_at"] >= window_start) &
            (group["attempted_at"] <= current_time)
        ]

        attempt_count = len(window)

        if attempt_count >= 4:
            priority = "HIGH"

        elif attempt_count >= 2:
            priority = "MEDIUM"

        else:
            continue

        candidates.append({
            "account_ref": account,
            "institution_ref": group.loc[i, "institution_ref"],
            "window_start": window["attempted_at"].min(),
            "window_end": current_time,
            "problem_attempts": attempt_count,
            "priority": priority
        })

    # 4. Combine overlapping alert windows
    if candidates:

        candidates.sort(key=lambda x: x["window_start"])

        cluster = [candidates[0]]
        cluster_end = candidates[0]["window_end"]

        for candidate in candidates[1:]:

            if candidate["window_start"] <= cluster_end:

                cluster.append(candidate)

                cluster_end = max(
                    cluster_end,
                    candidate["window_end"]
                )

            else:

                # Keep the strongest alert in this cluster
                best_alert = max(
                    cluster,
                    key=lambda x: x["problem_attempts"]
                )

                alerts.append(best_alert)

                cluster = [candidate]
                cluster_end = candidate["window_end"]

        # Save the final cluster
        best_alert = max(
            cluster,
            key=lambda x: x["problem_attempts"]
        )

        alerts.append(best_alert)


# 5. Create final alert report
alerts_df = pd.DataFrame(alerts)

if not alerts_df.empty:

    alerts_df = alerts_df.sort_values(
        ["priority", "problem_attempts"],
        ascending=[True, False]
    )

    print("\nACCOUNT-LEVEL RETRIEVAL ALERTS")

    print(alerts_df.to_string(index=False))

    print("\nALERT SUMMARY")

    print("Total alerts:", len(alerts_df))

    print("\nPriority breakdown:")

    print(alerts_df["priority"].value_counts())

    alerts_df.to_csv(
        "account_retrieval_alerts.csv",
        index=False
    )

    print("\nAlert report saved successfully.")

else:

    print("No repeated retrieval problems detected.")
