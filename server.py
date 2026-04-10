"""
server.py
~~~~~~~~~
SQL Query Executor — MCP Server

A Model Context Protocol (MCP) server that exposes tools for executing
SQL queries, retrieving database schemas, and explaining queries using
Google Gemini. Designed to work with Claude Desktop and other MCP clients.

Usage:
    python server.py              # Run with stdio transport
    mcp dev server.py             # Run with MCP Inspector (development)
"""

from mcp.server.fastmcp import FastMCP

from tools.query_executor import run_sql_query as _run_sql_query
from tools.explain import explain_query as _explain_query
from db.schema import get_schema as _get_schema

# ── Initialize MCP Server ────────────────────────────────────
mcp = FastMCP(
    "SQL Query Executor",
    instructions=(
        "Execute SQL queries on a local MySQL database, "
        "retrieve schema information, and get AI-powered query explanations."
    ),
)


# ── Tool: run_sql_query ──────────────────────────────────────
@mcp.tool()
def run_sql_query(query: str) -> str:
    """Execute a SELECT query on the local MySQL database.

    Only SELECT queries are allowed for safety. Results are returned
    as a formatted table. All queries are logged.

    Args:
        query: A SQL SELECT statement to execute.
              Examples:
              - SELECT * FROM employees
              - SELECT name, salary FROM employees WHERE department = 'Engineering'
              - SELECT department, AVG(salary) FROM employees GROUP BY department
    """
    return _run_sql_query(query)


# ── Tool: get_schema ─────────────────────────────────────────
@mcp.tool()
def get_schema() -> str:
    """Retrieve the complete database schema.

    Returns all tables in the database with their column definitions,
    including column name, type, nullability, keys, defaults, and row counts.
    Useful for understanding the database structure before writing queries.
    """
    try:
        return _get_schema()
    except ConnectionError as e:
        return f"❌ Database Connection Error:\n{e}"
    except Exception as e:
        return f"❌ Schema Retrieval Error:\n{type(e).__name__}: {e}"


# ── Tool: explain_query ──────────────────────────────────────
@mcp.tool()
def explain_query(query: str) -> str:
    """Explain a SQL query in simple, human-readable terms.

    Uses Google Gemini AI to break down the query and describe
    what each part does. Useful for learning SQL or understanding
    complex queries.

    Args:
        query: Any SQL query to explain.
              Example: SELECT name, salary FROM employees WHERE salary > 80000
    """
    return _explain_query(query)


# ── Entry Point ──────────────────────────────────────────────
if __name__ == "__main__":
    mcp.run()
