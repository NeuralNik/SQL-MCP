# 🗄️ SQL Query Executor — MCP Server

A production-ready **Model Context Protocol (MCP)** server that lets AI assistants like **Claude Desktop** execute SQL queries on your local MySQL database. Powered by **Google Gemini** for intelligent query explanations.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange?logo=mysql)
![MCP](https://img.shields.io/badge/MCP-v1.27+-green)
![Gemini](https://img.shields.io/badge/Gemini-2.5--Pro-purple?logo=google)

---

## ✨ Features

| Tool | Description |
|------|-------------|
| `run_sql_query` | Execute SELECT queries with formatted table output |
| `get_schema` | Retrieve complete database schema (tables, columns, types) |
| `explain_query` | Get AI-powered, plain-English explanations of SQL queries |

- 🔒 **Safe by design** — Only SELECT queries are allowed
- 📊 **Clean output** — Results formatted as readable grid tables
- 📝 **Query logging** — All executed queries logged to `logs/queries.log`
- 🤖 **Gemini AI** — Natural language query explanations
- 🔌 **MCP compatible** — Works with Claude Desktop and any MCP client

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| Python 3.10+ | Core language |
| MCP Python SDK (FastMCP) | MCP server framework |
| mysql-connector-python | MySQL database driver |
| tabulate | Table formatting |
| google-genai | Gemini AI integration |
| python-dotenv | Environment variable management |

---

## 📁 Project Structure

```
sqlMCP/
├── server.py                  # MCP server entry point
├── db/
│   ├── __init__.py
│   ├── connection.py          # MySQL connection helper
│   └── schema.py              # Schema introspection
├── tools/
│   ├── __init__.py
│   ├── query_executor.py      # Query execution + validation + logging
│   └── explain.py             # Gemini-powered query explanation
├── utils/
│   ├── __init__.py
│   ├── formatter.py           # Tabulate result formatting
│   └── validator.py           # SELECT-only validation
├── logs/
│   └── queries.log            # Auto-generated query log
├── setup_db.sql               # Database setup script
├── .env                       # Environment variables (not in git)
├── .env.example               # Template for .env
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

---

## 🚀 Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd sqlMCP
```

### 2. Create a Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1

# Windows (CMD):
venv\Scripts\activate.bat

# macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up MySQL Database

Make sure MySQL is running locally, then execute the setup script:

```bash
# Using MySQL CLI
mysql -u root -p < setup_db.sql

# Or open MySQL Workbench and run setup_db.sql
```

This creates the `company_db` database with an `employees` table containing 10 sample records.

### 5. Configure Environment Variables

Copy the example file and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env`:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_actual_password
DB_NAME=company_db
GEMINI_API_KEY=your_actual_gemini_api_key
GEMINI_MODEL=gemini-2.5-pro
```

### 6. Get a Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/apikey)
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy the key and paste it into your `.env` file as `GEMINI_API_KEY`

---

## ▶️ How to Run

### Development Mode (MCP Inspector)

Test your server with the built-in inspector:

```bash
mcp dev server.py
```

This opens a web UI where you can test all three tools interactively.

### Production Mode (stdio)

```bash
python server.py
```

---

## 🔌 Claude Desktop Integration

### Step 1: Locate the Config File

- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`

### Step 2: Add the Server Configuration

```json
{
  "mcpServers": {
    "sql-query-executor": {
      "command": "C:\\Users\\YOUR_USER\\Code\\sqlMCP\\venv\\Scripts\\python.exe",
      "args": ["C:\\Users\\YOUR_USER\\Code\\sqlMCP\\server.py"]
    }
  }
}
```

> **Important:** Use the full path to the Python executable inside your virtual environment.

### Step 3: Restart Claude Desktop

Close and reopen Claude Desktop. You should see the SQL Query Executor tools available in the tools menu.

---

## 📝 Sample Queries

Once connected, try these queries in Claude Desktop:

```
Use the run_sql_query tool to: SELECT * FROM employees
```

```
Use get_schema to show me the database structure
```

```
Use run_sql_query: SELECT department, COUNT(*) as count, AVG(salary) as avg_salary FROM employees GROUP BY department
```

```
Use explain_query to explain: SELECT name, salary FROM employees WHERE salary > (SELECT AVG(salary) FROM employees)
```

---

## 🔍 Troubleshooting

### MySQL Connection Refused
- Ensure MySQL is running: `mysql -u root -p -e "SELECT 1"`
- Check `.env` credentials match your MySQL setup
- Verify the port (default: 3306)

### "Only SELECT queries allowed"
- The server intentionally blocks INSERT, UPDATE, DELETE, DROP, etc.
- This is a safety feature — only read operations are permitted

### Gemini API Errors
- Verify your API key is valid at [Google AI Studio](https://aistudio.google.com/)
- Check you have API quota remaining
- Ensure `google-genai` is installed: `pip install google-genai`

### MCP Tools Not Showing in Claude Desktop
- Verify the config JSON path and syntax
- Use absolute paths in the config
- Point to the venv Python, not the system Python
- Restart Claude Desktop after config changes

### Import Errors
- Make sure you activated the virtual environment
- Run `pip install -r requirements.txt` again

---

## 📄 License

MIT License — feel free to use, modify, and distribute.
