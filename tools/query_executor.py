"""
tools/query_executor.py
~~~~~~~~~~~~~~~~~~~~~~~
SQL query execution tool.

Validates, executes, formats, and logs SELECT queries
against the local MySQL database.
"""

import logging
import os
from datetime import datetime

from db.connection import DatabaseConnection
from utils.validator import validate_select_only
from utils.formatter import format_results

# ── Logging Setup ────────────────────────────────────────────
# Ensure logs directory exists
LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "queries.log")

logger = logging.getLogger("query_executor")
logger.setLevel(logging.INFO)

# File handler — append mode
if not logger.handlers:
    file_handler = logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8")
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    )
    logger.addHandler(file_handler)


def run_sql_query(query: str) -> str:
    """Execute a SELECT query and return formatted results.

    Args:
        query: SQL SELECT query to execute.

    Returns:
        Formatted table string with query results, or an error message.
    """
    # Step 1: Validate — only SELECT allowed
    try:
        validate_select_only(query)
    except ValueError as e:
        logger.warning(f"REJECTED | {query.strip()} | Reason: {e}")
        return f"❌ Query Rejected:\n{e}"

    # Step 2: Execute
    try:
        with DatabaseConnection() as (conn, cursor):
            cursor.execute(query)
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]

        # Step 3: Format
        result = format_results(columns, rows)

        # Step 4: Log success
        logger.info(f"SUCCESS | {query.strip()} | Rows: {len(rows)}")

        return result

    except ConnectionError as e:
        logger.error(f"CONNECTION_ERROR | {query.strip()} | {e}")
        return f"❌ Database Connection Error:\n{e}"

    except Exception as e:
        logger.error(f"EXECUTION_ERROR | {query.strip()} | {e}")
        return f"❌ Query Execution Error:\n{type(e).__name__}: {e}"
