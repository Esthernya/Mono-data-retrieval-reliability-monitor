
import pandas as pd

# 1. Load the synthetic dataset
df = pd.read_csv("mono_retrieval_dataset.csv")
df["attempted_at"] = pd.to_datetime(df["attempted_at"])

# 2. Keep incomplete or unsuccessful retrievals
problem_statuses = ["PARTIAL", "FAILED", "UNAVAILABLE"]

problems = df[
    df["data_status"].isin(problem_statuses)
].copy()

all_alerts = []

# 3. Analyse each institution separately
for institution, group in problems.groupby("institution_ref"):

    group = group.sort_values("attempted_at").reset_index(drop=True)

    candidates = []

    # 4. Test every distinct timestamp as a window start
    for start_time in group["attempted_at"].drop_duplicates():

        end_time = start_time + pd.Timedelta(minutes=60)

        window = group[
            (group["attempted_at"] >= start_time) &
            (group["attempted_at"] <= end_time)
        ]

        affected_accounts = window["account_ref"].nunique()

        if affected_accounts >= 4:
            priority = "HIGH"
        elif affected_accounts >= 2:
            priority = "MEDIUM"
        else:
            continue

        candidates.append({
            "institution_ref": institution,
            "window_start": start_time,
            "window_end": window["attempted_at"].max(),
            "coverage_end": end_time,
            "affected_accounts": affected_accounts,
            "total_problem_attempts": len(window),
            "priority": priority
        })

    # 5. Group overlapping candidate windows
    candidates.sort(key=lambda x: x["window_start"])

    clusters = []
    current_cluster = []

    for candidate in candidates:

        if not current_cluster:
            current_cluster.append(candidate)

        elif candidate["window_start"] <= max(
            item["coverage_end"] for item in current_cluster
        ):
            current_cluster.append(candidate)

        else:
            clusters.append(current_cluster)
            current_cluster = [candidate]

    if current_cluster:
        clusters.append(current_cluster)

    # 6. Keep the strongest candidate from each cluster
    for cluster in clusters:

        strongest = max(
            cluster,
            key=lambda x: (
                x["affected_accounts"],
                x["total_problem_attempts"]
            )
        )

        all_alerts.append({
            key: value
            for key, value in strongest.items()
            if key != "coverage_end"
        })

# 7. Create refined report
refined = pd.DataFrame(all_alerts)

if not refined.empty:
    refined = refined.sort_values(
        ["institution_ref", "window_start"]
    )

# 8. Compare original and refined results
original = pd.read_csv("institution_retrieval_alerts.csv")

print("\nINSTITUTION ALERT REFINEMENT")
print("Original alert windows:", len(original))
print("Refined alert windows:", len(refined))

print("\nREFINED PRIORITY DISTRIBUTION")
print(refined["priority"].value_counts())

print("\nREFINED ALERTS BY INSTITUTION")
print(
    refined.groupby("institution_ref")
    .size()
    .rename("total_alerts")
)

# 9. Check the deliberately inserted test scenario
test_alerts = refined[
    (refined["institution_ref"] == "INST002") &
    (refined["window_start"].dt.strftime("%Y-%m-%d") == "2026-11-05")
]

print("\nNOVEMBER 5 TEST SCENARIO")
print(test_alerts.to_string(index=False))

# 10. Save refined report
refined.to_csv(
    "institution_retrieval_alerts_refined.csv",
    index=False
)

print("\nRefined report saved successfully.")
