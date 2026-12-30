
from pathlib import Path

files_to_check = [
    "data_dictionary.md",
    "institution_reliability_summary.csv",
    "institution_status_breakdown.csv",
    "monthly_institution_trends.csv",
    "institution_retrieval_alerts_refined.csv"
]

print("\nDAY 2 DOCUMENTATION CHECK")

for filename in files_to_check:
    file = Path(filename)

    if file.exists():
        print(f"[FOUND] {filename} - {file.stat().st_size} bytes")
    else:
        print(f"[MISSING] {filename}")
