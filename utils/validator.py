"""
utils/validator.py
~~~~~~~~~~~~~~~~~~
SQL query validation utilities.

Ensures only SELECT queries are allowed for safe, read-only access
to the database.
"""

import re

# SQL statements that modify data or structure — must be blocked
BLOCKED_KEYWORDS = [
    "INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "CREATE",
    "TRUNCATE", "REPLACE", "MERGE", "GRANT", "REVOKE",
    "EXEC", "EXECUTE", "CALL",
]


def validate_select_only(query: str) -> None:
    """Validate that a SQL query is a SELECT statement only.

    Args:
        query: The SQL query string to validate.

    Raises:
        ValueError: If the query is empty, not a SELECT statement,
                    or contains dangerous keywords.
    """
    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    # Remove SQL comments (single-line and multi-line)
    cleaned = re.sub(r"--.*$", "", query, flags=re.MULTILINE)  # -- comments
    cleaned = re.sub(r"/\*.*?\*/", "", cleaned, flags=re.DOTALL)  # /* */ comments

    # Normalize whitespace
    cleaned = " ".join(cleaned.split()).strip()

    if not cleaned:
        raise ValueError("Query cannot be empty (after removing comments).")

    # Check if the query starts with SELECT
    if not cleaned.upper().startswith("SELECT"):
        raise ValueError(
            f"Only SELECT queries are allowed.\n"
            f"Your query starts with: '{cleaned.split()[0]}'\n"
            f"Please use a SELECT statement."
        )

    # Additional safety: check for dangerous keywords anywhere in the query
    # This catches subquery-based attacks like: SELECT * FROM x; DROP TABLE y
    upper_query = cleaned.upper()
    for keyword in BLOCKED_KEYWORDS:
        # Use word boundary matching to avoid false positives
        # (e.g., "UPDATED_AT" column name should not trigger "UPDATE")
        pattern = rf"\b{keyword}\b"
        if re.search(pattern, upper_query):
            raise ValueError(
                f"Query contains blocked keyword: '{keyword}'.\n"
                f"Only pure SELECT queries are allowed for safety.\n"
                f"Blocked keywords: {', '.join(BLOCKED_KEYWORDS)}"
            )
