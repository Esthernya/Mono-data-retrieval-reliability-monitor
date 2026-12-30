
import subprocess
import sys
from pathlib import Path
from datetime import datetime

folder = Path(__file__).resolve().parent

scripts = [
    "check_data.py",
    "analyze_retrievals.py",
    "analyze_institution_patterns.py",
    "refine_institution_alerts.py",
    "institution_reliability_summary.py",
    "institution_status_breakdown.py",
    "monthly_institution_trends.py",
    "classify_retrieval_severity.py",
    "calculate_retrieval_impact.py",
    "generate_operational_recommendations.py",
    "generate_incident_summaries.py",
    "load_dataset_to_sqlite.py",
    "export_sql_institution_summary.py",
    "export_sql_monthly_trends.py",
    "export_sql_status_breakdown.py",
    "verify_sql_python_outputs.py"
]

print("=" * 55)
print("MONO DATA RETRIEVAL PIPELINE")
print("Started:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("=" * 55)

for number, script in enumerate(scripts, start=1):
    print(f"\n[{number}/{len(scripts)}] Running {script}")
    print("-" * 55)

    try:
        subprocess.run(
            [sys.executable, str(folder / script)],
            cwd=folder,
            check=True
        )
        print(f"COMPLETED: {script}")

    except subprocess.CalledProcessError as error:
        print(f"\nPIPELINE FAILED: {script}")
        print("Exit code:", error.returncode)
        sys.exit(error.returncode)

print("\n" + "=" * 55)
print("PIPELINE COMPLETED SUCCESSFULLY")
print("Finished:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("=" * 55)
