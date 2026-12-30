
import sqlite3
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent
database_path = project_folder / "mono_retrieval.db"
output_path = project_folder / "sql_monthly_institution_trends.csv"

connection = sqlite3.connect(database_path)

query = """
SELECT
    institution_ref,

    strftime('%Y-%m', attempted_at) AS month,

    COUNT(*) AS total_attempts,

    SUM(
        CASE
            WHEN data_status IN ('FAILED', 'UNAVAILABLE', 'PARTIAL')
            THEN 1 ELSE 0
        END
    ) AS problem_attempts,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN data_status IN ('FAILED', 'UNAVAILABLE', 'PARTIAL')
                THEN 1 ELSE 0
            END
        ) / COUNT(*), 2
    ) AS problem_rate_pct

FROM retrieval_attempts

GROUP BY
    institution_ref,
    strftime('%Y-%m', attempted_at)

ORDER BY
    institution_ref,
    month;
"""

df = pd.read_sql_query(query, connection)

df.to_csv(output_path, index=False)

print("\nMONTHLY INSTITUTION RELIABILITY TRENDS")
print(df.to_string(index=False))

print("\nTOTAL MONTHLY RECORDS:", len(df))
print("TOTAL ATTEMPTS:", df["total_attempts"].sum())
print("TOTAL PROBLEM ATTEMPTS:", df["problem_attempts"].sum())

print("\nCSV SAVED:", output_path.name)

connection.close()
