
import pandas as pd

df = pd.read_csv("mono_retrieval_dataset.csv")

# Check how many institutions each account belongs to
institution_check = (
    df.groupby("account_ref")["institution_ref"]
    .nunique()
)

print("Accounts linked to multiple institutions:")
print(institution_check[institution_check > 1])

print("\nMissing values:")
print(df.isnull().sum())

print("\nNumber of duplicate attempt IDs:")
print(df["attempt_id"].duplicated().sum())

print("\nACC001 test scenario:")
print(
    df[
        (df["account_ref"] == "ACC001") &
        (df["attempted_at"].str.startswith("2026-10-15"))
    ][["attempted_at", "data_status", "institution_ref"]]
)

print("\nWider institution failure scenario:")
print(
    df[
        (df["attempted_at"].str.startswith("2026-11-05")) &
        (df["account_ref"].isin(
            [f"ACC{i:03d}" for i in range(10, 18)]
        )) &
        (df["data_status"] == "FAILED")
    ][["account_ref", "attempted_at", "data_status", "institution_ref"]]
)