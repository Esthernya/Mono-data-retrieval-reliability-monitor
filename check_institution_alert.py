import pandas as pd

alerts = pd.read_csv("institution_retrieval_alerts.csv")

# Check the deliberately inserted November 5 scenario
result = alerts[
    (alerts["institution_ref"] == "INST002") &
    (alerts["window_start"].str.startswith("2026-11-05"))
]

print("\nINST002 ALERTS ON NOVEMBER 5")

print(result.to_string(index=False))

print("\nHIGH PRIORITY ALERTS")

print(
    alerts[alerts["priority"] == "HIGH"].to_string(index=False)
)