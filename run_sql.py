import sqlite3
from pathlib import Path

project_folder = Path(__file__).resolve().parent
database_path = project_folder / "mono_retrieval.db"

connection = sqlite3.connect(database_path)

query = """
SELECT
    r.attempt_id,
    r.account_ref,
    r.institution_ref,
    i.institution_name,
    i.institution_type,
    r.data_status
FROM retrieval_attempts AS r
INNER JOIN institutions AS i
    ON r.institution_ref = i.institution_ref
LIMIT 10;
"""

results = connection.execute(query).fetchall()

print("\nJOIN RESULTS")

for row in results:
    print(row)

print("\nTotal records returned:", len(results))

connection.close()