
import sqlite3
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent
database_path = project_folder / "mono_retrieval.db"
output_path = project_folder / "sql_institution_reliability_summary.csv"

connection = sqlite3.connect(database_path)

query = """
SELECT
    institution_ref,

    COUNT(*) AS total_attempts,

    SUM(
        CASE
            WHEN data_status IN ('FAILED', 'UNAVAILABLE', 'PARTIAL')
            THEN 1 ELSE 0
        END
    ) AS problem_attempts,

    COUNT(
        DISTINCT CASE
            WHEN data_status IN ('FAILED', 'UNAVAILABLE', 'PARTIAL')
            THEN account_ref
        END
    ) AS affected_accounts,

    SUM(
        CASE
            WHEN data_status IN ('FAILED', 'UNAVAILABLE')
            THEN 1 ELSE 0
        END
    ) AS high_severity_attempts,

    SUM(
        CASE
            WHEN data_status = 'PARTIAL'
            THEN 1 ELSE 0
        END
    ) AS medium_severity_attempts,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN data_status IN ('FAILED', 'UNAVAILABLE', 'PARTIAL')
                THEN 1 ELSE 0
            END
        ) / COUNT(*), 2
    ) AS problem_rate_pct,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN data_status IN ('FAILED', 'UNAVAILABLE')
                THEN 1 ELSE 0
            END
        ) /
        NULLIF(
            SUM(
                CASE
                    WHEN data_status IN ('FAILED', 'UNAVAILABLE', 'PARTIAL')
                    THEN 1 ELSE 0
                END
            ), 0
        ), 2
    ) AS high_severity_pct_of_problem_attempts

FROM retrieval_attempts

GROUP BY institution_ref

ORDER BY problem_rate_pct DESC;
"""

df = pd.read_sql_query(query, connection)

df.to_csv(output_path, index=False)

print("\nSQL INSTITUTION RELIABILITY SUMMARY")
print(df.to_string(index=False))

print("\nTOTAL INSTITUTIONS:", len(df))
print("TOTAL ATTEMPTS:", df["total_attempts"].sum())
print("TOTAL PROBLEM ATTEMPTS:", df["problem_attempts"].sum())

print("\nCSV SAVED:", output_path.name)

connection.close()
