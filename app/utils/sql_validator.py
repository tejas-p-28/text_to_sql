"""
SQL query validation utilities
"""

import re
from typing import List, Set

# Dangerous SQL keywords that should be blocked
DANGEROUS_KEYWORDS = {
    'DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'CREATE',
    'TRUNCATE', 'EXEC', 'EXECUTE', 'MERGE', 'BULK', 'SHUTDOWN',
    'BACKUP', 'RESTORE', 'GRANT', 'REVOKE'
}

# Allowed SQL keywords for SELECT queries
ALLOWED_KEYWORDS = {
    'SELECT', 'FROM', 'WHERE', 'JOIN', 'INNER', 'LEFT', 'RIGHT', 'FULL',
    'OUTER', 'ON', 'GROUP', 'BY', 'HAVING', 'ORDER', 'ASC', 'DESC',
    'LIMIT', 'OFFSET', 'DISTINCT', 'AS', 'AND', 'OR', 'NOT', 'IN',
    'BETWEEN', 'LIKE', 'IS', 'NULL', 'COUNT', 'SUM', 'AVG', 'MIN',
    'MAX', 'CASE', 'WHEN', 'THEN', 'ELSE', 'END', 'UNION', 'ALL'
}

def validate_sql_query(sql_query: str) -> bool:
    """
    Validate SQL query for safety

    Args:
        sql_query: The SQL query to validate

    Returns:
        bool: True if query is safe, False otherwise
    """
    if not sql_query or not sql_query.strip():
        return False

    query_upper = sql_query.upper().strip()

    # Check for dangerous keywords
    for keyword in DANGEROUS_KEYWORDS:
        if re.search(r'\b' + keyword + r'\b', query_upper):
            return False

    # Must start with SELECT
    if not query_upper.startswith('SELECT'):
        return False

    # Check for potentially dangerous patterns
    dangerous_patterns = [
        r';\s*(DROP|DELETE|UPDATE|INSERT)',  # Multiple statements
        r'--',  # Comments that might hide malicious code
        r'/\*.*\*/',  # Block comments
        r';\s*$',  # Ends with semicolon (might indicate multiple statements)
    ]

    for pattern in dangerous_patterns:
        if re.search(pattern, query_upper, re.IGNORECASE | re.DOTALL):
            return False

    return True

def sanitize_sql_query(sql_query: str) -> str:
    """
    Sanitize SQL query by removing potentially dangerous elements

    Args:
        sql_query: The SQL query to sanitize

    Returns:
        str: Sanitized SQL query
    """
    # Remove comments
    query = re.sub(r'--.*$', '', sql_query, flags=re.MULTILINE)
    query = re.sub(r'/\*.*?\*/', '', query, flags=re.DOTALL)

    # Remove extra whitespace
    query = ' '.join(query.split())

    return query.strip()

def extract_table_names(sql_query: str) -> List[str]:
    """
    Extract table names from SQL query (basic implementation)

    Args:
        sql_query: The SQL query

    Returns:
        List[str]: List of table names found in the query
    """
    # Simple regex to find table names after FROM and JOIN
    from_pattern = r'\bFROM\s+(\w+)'
    join_pattern = r'\bJOIN\s+(\w+)'

    tables = []

    # Find tables after FROM
    from_matches = re.findall(from_pattern, sql_query, re.IGNORECASE)
    tables.extend(from_matches)

    # Find tables after JOIN
    join_matches = re.findall(join_pattern, sql_query, re.IGNORECASE)
    tables.extend(join_matches)

    return list(set(tables))  # Remove duplicates