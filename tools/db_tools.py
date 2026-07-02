"""
Database Tools
==============
LangChain tools that let the AI agent query each SQLite database.
Each tool accepts a SQL query, executes it, and returns the results.
"""

import os
import sqlite3
from langchain_core.tools import StructuredTool

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASES_DIR = os.path.join(BASE_DIR, "databases")


# ---------------------------------------------------------------------------
# Helper: run a raw SQL query against a database
# ---------------------------------------------------------------------------
def _run_query(db_path: str, query: str, max_rows: int = 50) -> str:
    """Execute a SQL query and return formatted results."""
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchmany(max_rows)

        if not rows:
            conn.close()
            return "Query executed successfully but returned no results."

        # Get column names
        columns = rows[0].keys()

        # Format results
        results = []
        for row in rows:
            row_dict = {col: row[col] for col in columns}
            results.append(row_dict)

        extra = cursor.fetchone()
        remaining = " (showing first {} rows)".format(max_rows) if extra else ""
        conn.close()

        output = "Found {} result(s){}:\n\n".format(len(results), remaining)
        for i, row in enumerate(results, 1):
            output += "--- Result {} ---\n".format(i)
            for key, value in row.items():
                output += "  {}: {}\n".format(key, value)
            output += "\n"

        return output

    except Exception as e:
        return "SQL Error: {}".format(str(e))


def _get_table_schema(db_path: str, table_name: str) -> str:
    """Get the schema of a table for prompt context."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("PRAGMA table_info({})".format(table_name))
    columns = cursor.fetchall()
    conn.close()

    schema_lines = ["  - {} ({})".format(col[1], col[2]) for col in columns]
    return "\n".join(schema_lines)


# ---------------------------------------------------------------------------
# Tool: Hospitals
# ---------------------------------------------------------------------------
def get_hospitals_tool():
    db_path = os.path.join(DATABASES_DIR, "hospitals.db")
    schema = _get_table_schema(db_path, "hospitals")

    def _query_hospitals(sql_query: str) -> str:
        """Execute SQL against the hospitals database."""
        return _run_query(db_path, sql_query)

    description = (
        "Query the Bangladesh Hospitals database using SQL. "
        "Use this tool for ANY question about hospitals, clinics, health facilities, "
        "medical centers, divisional health offices, or healthcare infrastructure "
        "in Bangladesh.\n\n"
        "The 'hospitals' table has these columns:\n"
        "{schema}\n\n"
        "IMPORTANT GUIDELINES:\n"
        "- The table name is 'hospitals'.\n"
        "- 'division' contains: Dhaka, Chattogram, Rajshahi, Khulna, Barishal, Sylhet, Rangpur, Mymensingh.\n"
        "- 'type' contains values like: District Hospital, Upazila Health Complex, Medical College Hospital, "
        "Union Sub Center, Community Clinic, etc.\n"
        "- 'is_private' is 0 for government, 1 for private.\n"
        "- 'agency' contains: DGHS, DGFP, etc.\n"
        "- Use LIKE with % for partial text matching.\n"
        "- Always use LIMIT to restrict results (max 20).\n\n"
        "Input should be a valid SQLite SQL query string."
    ).format(schema=schema)

    return StructuredTool.from_function(
        func=_query_hospitals,
        name="query_hospitals_db",
        description=description,
    )


# ---------------------------------------------------------------------------
# Tool: Institutions
# ---------------------------------------------------------------------------
def get_institutions_tool():
    db_path = os.path.join(DATABASES_DIR, "institutions.db")
    schema = _get_table_schema(db_path, "institutions")

    def _query_institutions(sql_query: str) -> str:
        """Execute SQL against the institutions database."""
        return _run_query(db_path, sql_query)

    description = (
        "Query the Bangladesh Institutions database using SQL. "
        "Use this tool for ANY question about educational institutions, schools, "
        "colleges, universities, madrashas, government or private institutions "
        "in Bangladesh.\n\n"
        "The 'institutions' table has these columns:\n"
        "{schema}\n\n"
        "IMPORTANT GUIDELINES:\n"
        "- The table name is 'institutions'.\n"
        "- 'institute_type' contains: School, College, Madrasha, School and College, Technical and Vocational.\n"
        "- 'division' contains: BARISAL, CHITTAGONG, DHAKA, KHULNA, RAJSHAHI, RANGPUR, SYLHET, MYMENSINGH.\n"
        "- 'management_type' contains: GOVERNMENT, NON-GOVERNMENT, etc.\n"
        "- 'education_level' contains: Secondary, Higher Secondary, Degree (Pass), Degree (Hons), Masters, "
        "Dakhil, Alim, Fazil, Kamil, HSC (BM), HSC (VOC), SSC (VOC), etc.\n"
        "- 'student_type' contains: BOYS, GIRLS, CO-EDUCATION JOINT.\n"
        "- Use LIKE with % for partial text matching.\n"
        "- Always use LIMIT to restrict results (max 20).\n\n"
        "Input should be a valid SQLite SQL query string."
    ).format(schema=schema)

    return StructuredTool.from_function(
        func=_query_institutions,
        name="query_institutions_db",
        description=description,
    )


# ---------------------------------------------------------------------------
# Tool: Restaurants
# ---------------------------------------------------------------------------
def get_restaurants_tool():
    db_path = os.path.join(DATABASES_DIR, "restaurants.db")
    schema = _get_table_schema(db_path, "restaurants")

    def _query_restaurants(sql_query: str) -> str:
        """Execute SQL against the restaurants database."""
        return _run_query(db_path, sql_query)

    description = (
        "Query the Bangladesh Restaurants database using SQL. "
        "Use this tool for ANY question about restaurants, food places, eateries, "
        "dining, or food-related establishments in Bangladesh.\n\n"
        "The 'restaurants' table has these columns:\n"
        "{schema}\n\n"
        "IMPORTANT GUIDELINES:\n"
        "- The table name is 'restaurants'.\n"
        "- 'rating' is a float from 0 to 5 (0 often means no rating).\n"
        "- 'address' contains the full address text including city/area names.\n"
        "- To find restaurants in a city, use: address LIKE '%CityName%'\n"
        "- To find restaurants by name, use: name LIKE '%keyword%'\n"
        "- Use 'rating > 0' to exclude unrated restaurants.\n"
        "- Always use LIMIT to restrict results (max 20).\n"
        "- Order by rating DESC to get top-rated restaurants.\n\n"
        "Input should be a valid SQLite SQL query string."
    ).format(schema=schema)

    return StructuredTool.from_function(
        func=_query_restaurants,
        name="query_restaurants_db",
        description=description,
    )
