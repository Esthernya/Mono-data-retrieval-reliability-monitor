
import pandas as pd
import random
from datetime import datetime, timedelta

# Make results reproducible
random.seed(42)

# Dataset period
start_date = datetime(2026, 9, 1)
end_date = datetime(2026, 11, 9)

accounts = [f"ACC{i:03d}" for i in range(1, 101)]
institutions = [f"INST{i:03d}" for i in range(1, 6)]

# Assign each account to one consistent institution
account_institution = {
    account: institutions[(int(account[-3:]) - 1) // 20]
    for account in accounts
}

# Reserve these accounts for our wider failure scenario
for i in range(10, 18):
    account_institution[f"ACC{i:03d}"] = "INST002"
    
records = []
attempt_number = 1

# Generate ordinary retrieval activity
current_date = start_date

while current_date <= end_date:
    for account in accounts:

        # Not every account attempts retrieval every day
        if random.random() < 0.35:
            continue

        attempts_today = random.randint(1, 3)

        for _ in range(attempts_today):
            status = random.choices(
                ["AVAILABLE", "PARTIAL", "FAILED", "UNAVAILABLE"],
                weights=[75, 12, 8, 5]
            )[0]

            if status == "AVAILABLE":
                retrieved = "balance,transactions"
                has_new_data = random.choice([True, False])
                error = "none"

            elif status == "PARTIAL":
                retrieved = random.choice(["balance", "transactions"])
                has_new_data = random.choice([True, False])
                error = "incomplete_retrieval"

            elif status == "FAILED":
                retrieved = "none"
                has_new_data = False
                error = "retrieval_failure"

            else:
                retrieved = "none"
                has_new_data = False
                error = "unavailable"

            attempted_at = current_date.replace(
                hour=random.randint(8, 17),
                minute=random.randint(0, 59)
            )

            records.append({
                "attempt_id": f"A{attempt_number:06d}",
                "account_ref": account,
                "attempted_at": attempted_at,
                "data_status": status,
                "retrieved_data": retrieved,
                "has_new_data": has_new_data,
                "institution_ref": account_institution[account],
                "error_category": error
            })

            attempt_number += 1

    current_date += timedelta(days=1)

# Add a deliberate repeated problem for one account
for i in range(5):
    records.append({
        "attempt_id": f"A{attempt_number:06d}",
        "account_ref": "ACC001",
        "attempted_at": datetime(2026, 10, 15, 9, 0) + timedelta(minutes=10*i),
        "data_status": "FAILED",
        "retrieved_data": "none",
        "has_new_data": False,
        "institution_ref": "INST001",
        "error_category": "retrieval_failure"
    })
    attempt_number += 1

# Add a wider failure pattern affecting multiple accounts
for i in range(8):
    records.append({
        "attempt_id": f"A{attempt_number:06d}",
        "account_ref": f"ACC{i+10:03d}",
        "attempted_at": datetime(2026, 11, 5, 10, 0) + timedelta(minutes=i*2),
        "data_status": "FAILED",
        "retrieved_data": "none",
        "has_new_data": False,
        "institution_ref": account_institution[f"ACC{i+10:03d}"],
        "error_category": "retrieval_failure"
    })
    attempt_number += 1

# Convert records into a DataFrame
df = pd.DataFrame(records)

# Sort chronologically
df = df.sort_values("attempted_at").reset_index(drop=True)

# Export CSV
df.to_csv("mono_retrieval_dataset.csv", index=False)

# Display summary
print("DATASET CREATED SUCCESSFULLY")
print("Total records:", len(df))
print("Unique accounts:", df["account_ref"].nunique())
print("Institutions:", df["institution_ref"].nunique())

print("\nMonthly records:")
print(df.groupby(df["attempted_at"].dt.to_period("M")).size())

print("\nRetrieval status distribution:")
print(df["data_status"].value_counts())

print("\nDate range:")
print(df["attempted_at"].min(), "to", df["attempted_at"].max())
