"""
db/connection.py
~~~~~~~~~~~~~~~~
MySQL database connection helper.

Provides a context-manager that yields a MySQL connection
using credentials from environment variables.
"""

import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def get_db_config() -> dict:
    """Read database configuration from environment variables."""
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
        "database": os.getenv("DB_NAME", "company_db"),
    }


class DatabaseConnection:
    """Context manager for MySQL database connections.

    Usage:
        with DatabaseConnection() as (conn, cursor):
            cursor.execute("SELECT * FROM employees")
            rows = cursor.fetchall()
    """

    def __init__(self):
        self.connection = None
        self.cursor = None

    def __enter__(self):
        config = get_db_config()
        try:
            self.connection = mysql.connector.connect(**config)
            self.cursor = self.connection.cursor()
            return self.connection, self.cursor
        except Error as e:
            raise ConnectionError(
                f"Failed to connect to MySQL database.\n"
                f"  Host: {config['host']}:{config['port']}\n"
                f"  Database: {config['database']}\n"
                f"  Error: {e}\n\n"
                f"Please check your .env file and ensure MySQL is running."
            ) from e

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.cursor:
            self.cursor.close()
        if self.connection and self.connection.is_connected():
            self.connection.close()
        # Don't suppress exceptions
        return False
