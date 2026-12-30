
import sqlite3
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent
database_path = project_folder / "mono_retrieval.db"
output_path = project_folder / "sql_institution_status_breakdown.csv"

connection = sqlite3.connect(database_path)

query = """
SELECT
    institution_ref,
    data_status,
    COUNT(*) AS total_attempts

FROM retrieval_attempts

GROUP BY
    institution_ref,
    data_status

ORDER BY
    institution_ref,
    data_status;
"""

df = pd.read_sql_query(query, connection)

df.to_csv(output_path, index=False)

print("\nINSTITUTION RETRIEVAL STATUS BREAKDOWN")
print(df.to_string(index=False))

print("\nTOTAL RECORDS:", len(df))
print("TOTAL ATTEMPTS:", df["total_attempts"].sum())
print("\nCSV SAVED:", output_path.name)

connection.close()
