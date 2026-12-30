import pandas as pd
import sqlite3
from pathlib import Path

# Locate the project folder
project_folder = Path(__file__).resolve().parent

# Define file paths
csv_file = project_folder / "mono_retrieval_dataset.csv"
database_file = project_folder / "mono_retrieval.db"

# Load the existing dataset
df = pd.read_csv(csv_file)

# Connect to SQLite database
connection = sqlite3.connect(database_file)

# Import dataset into a SQL table
df.to_sql(
    "retrieval_attempts",
    connection,
    if_exists="replace",
    index=False
)

# Check total records
total_records = pd.read_sql_query(
    "SELECT COUNT(*) AS total_records FROM retrieval_attempts",
    connection
)

# Check retrieval statuses
status_summary = pd.read_sql_query(
    """
    SELECT
        data_status,
        COUNT(*) AS total_attempts
    FROM retrieval_attempts
    GROUP BY data_status
    ORDER BY total_attempts DESC
    """,
    connection
)

print("\nDATABASE IMPORT SUCCESSFUL")

print("\nTOTAL RECORDS")
print(total_records.to_string(index=False))

print("\nRETRIEVAL STATUS SUMMARY")
print(status_summary.to_string(index=False))

connection.close()

print("\nDatabase saved as mono_retrieval.db")