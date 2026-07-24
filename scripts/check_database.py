import sqlite3
import pandas as pd
from pathlib import Path


def check_database():
    """
    Connect to the SQLite database and inspect the superstore table.
    """

    database_path = Path("../data/superstore.db")

    connection = sqlite3.connect(database_path)

    query = """
    SELECT *
    FROM superstore
    LIMIT 5;
    """

    sample_data = pd.read_sql_query(query, connection)

    count_query = """
    SELECT COUNT(*) AS total_rows
    FROM superstore;
    """

    row_count = pd.read_sql_query(count_query, connection)

    connection.close()

    print("First 5 rows:")
    print(sample_data)

    print("\nTotal rows:")
    print(row_count)


if __name__ == "__main__":
    check_database()