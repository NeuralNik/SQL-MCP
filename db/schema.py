"""
db/schema.py
~~~~~~~~~~~~
Database schema introspection.

Retrieves table names and column details from the connected MySQL database,
formatted as a human-readable string.
"""

from tabulate import tabulate
from db.connection import DatabaseConnection


def get_schema() -> str:
    """Retrieve and format the complete database schema.

    Returns a formatted string showing all tables and their columns,
    including column name, type, nullability, key, default, and extra info.
    """
    with DatabaseConnection() as (conn, cursor):
        # Get all table names
        cursor.execute("SHOW TABLES")
        tables = [row[0] for row in cursor.fetchall()]

        if not tables:
            return "No tables found in the database."

        schema_parts = []
        schema_parts.append(f"Database Schema ({len(tables)} table(s))")
        schema_parts.append("=" * 50)

        for table_name in tables:
            # Get column details for each table
            cursor.execute(f"DESCRIBE `{table_name}`")
            columns = cursor.fetchall()

            # Column headers from DESCRIBE: Field, Type, Null, Key, Default, Extra
            headers = ["Column", "Type", "Null", "Key", "Default", "Extra"]

            # Format the table description
            schema_parts.append(f"\n📋 Table: {table_name}")
            schema_parts.append("-" * 40)
            schema_parts.append(
                tabulate(columns, headers=headers, tablefmt="grid")
            )

            # Get row count
            cursor.execute(f"SELECT COUNT(*) FROM `{table_name}`")
            count = cursor.fetchone()[0]
            schema_parts.append(f"  → {count} row(s)\n")

        return "\n".join(schema_parts)
