from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine

# ==========================================
# Database Configuration
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "business.db"

engine = create_engine(f"sqlite:///{DB_PATH}")


# ==========================================
# Execute SQL Query
# ==========================================

def run_query(query):
    """
    Execute any SQL query and return
    the result as a Pandas DataFrame.
    """
    return pd.read_sql(query, engine)


# ==========================================
# Show Table Columns
# ==========================================

def show_columns(table_name):
    """
    Returns the schema (columns)
    of a given table.
    """
    query = f"PRAGMA table_info({table_name});"
    return run_query(query)


# ==========================================
# Show All Tables
# ==========================================

def show_tables():
    """
    Returns all tables available
    in the SQLite database.
    """
    query = """
    SELECT name
    FROM sqlite_master
    WHERE type='table'
    ORDER BY name;
    """
    return run_query(query)