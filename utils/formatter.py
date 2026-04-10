"""
utils/formatter.py
~~~~~~~~~~~~~~~~~~
Query result formatting utilities.

Converts raw query results (columns + rows) into clean,
human-readable tables using the tabulate library.
"""

from tabulate import tabulate


def format_results(columns: list[str], rows: list[tuple]) -> str:
    """Format query results into a readable grid table.

    Args:
        columns: List of column names.
        rows: List of row tuples from the query result.

    Returns:
        A formatted string with the results in grid format,
        including a row count footer.
    """
    if not rows:
        return "Query executed successfully.\nNo rows returned (empty result set)."

    # Format using tabulate with grid style
    table = tabulate(rows, headers=columns, tablefmt="grid")

    # Add row count footer
    row_count = len(rows)
    footer = f"\n({row_count} row{'s' if row_count != 1 else ''} returned)"

    return table + footer
