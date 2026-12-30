
import pandas as pd

# Load the institution alert report
alerts = pd.read_csv("institution_retrieval_alerts.csv")

print("\n1. OVERALL ALERT SUMMARY")
print("Total alert windows:", len(alerts))
print("\nPriority distribution:")
print(alerts["priority"].value_counts())

print("\n2. ALERTS BY INSTITUTION")
print(
    alerts.groupby("institution_ref")
    .agg(
        total_alerts=("priority", "count"),
        high_alerts=("priority", lambda x: (x == "HIGH").sum()),
        medium_alerts=("priority", lambda x: (x == "MEDIUM").sum()),
        average_affected_accounts=("affected_accounts", "mean")
    )
    .sort_values("total_alerts", ascending=False)
    .round(2)
)

print("\n3. HIGH PRIORITY ALERTS BY MONTH")
alerts["window_start"] = pd.to_datetime(alerts["window_start"])
high_alerts = alerts[alerts["priority"] == "HIGH"].copy()

high_alerts["month"] = high_alerts["window_start"].dt.to_period("M")

print(
    high_alerts.groupby("month")
    .size()
    .rename("high_alert_count")
)

print("\n4. ALERTS WITH THE MOST AFFECTED ACCOUNTS")
print(
    alerts.sort_values("affected_accounts", ascending=False)
    [["institution_ref", "window_start", "affected_accounts",
      "total_problem_attempts", "priority"]]
    .head(10)
    .to_string(index=False)
)
