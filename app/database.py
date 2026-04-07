"""
Database utilities for SQLite operations
"""

import sqlite3
import pandas as pd
from typing import Optional, List, Dict, Any
from config import load_config

config = load_config()

def get_db_connection(db_path: str = None) -> sqlite3.Connection:
    """Create and return a database connection"""
    path = db_path or config["database_path"]
    return sqlite3.connect(path)

def execute_query(sql_query: str, db_path: str = None) -> Optional[pd.DataFrame]:
    """Execute SQL query and return results as DataFrame"""
    try:
        conn = get_db_connection(db_path)
        df = pd.read_sql_query(sql_query, conn)
        conn.close()
        return df
    except Exception as e:
        print(f"Error executing query: {e}")
        return None

def get_table_schema(db_path: str = None) -> Dict[str, List[str]]:
    """Get database schema information"""
    conn = get_db_connection(db_path)

    # Get all tables
    tables_query = "SELECT name FROM sqlite_master WHERE type='table';"
    tables_df = pd.read_sql_query(tables_query, conn)

    schema = {}
    for table_name in tables_df['name']:
        # Get column information for each table
        columns_query = f"PRAGMA table_info({table_name});"
        columns_df = pd.read_sql_query(columns_query, conn)
        schema[table_name] = columns_df['name'].tolist()

    conn.close()
    return schema

def validate_sql_query(sql_query: str) -> bool:
    """Basic validation to check if SQL query is safe to execute"""
    # Check for empty or whitespace-only queries
    if not sql_query or not sql_query.strip():
        return False

    # List of dangerous SQL keywords
    dangerous_keywords = [
        'DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'CREATE',
        'TRUNCATE', 'EXEC', 'EXECUTE', 'MERGE', 'BULK'
    ]

    query_upper = sql_query.upper()
    for keyword in dangerous_keywords:
        if keyword in query_upper:
            return False

    return True