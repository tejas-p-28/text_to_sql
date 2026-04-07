"""
Tests for database utilities
"""

import pytest
import pandas as pd
import sqlite3
from unittest.mock import patch, MagicMock
from app.database import execute_query, validate_sql_query, get_table_schema

class TestDatabase:
    """Test database operations"""

    def test_validate_sql_query_safe_select(self):
        """Test that safe SELECT queries are validated"""
        safe_query = "SELECT * FROM customers WHERE country = 'Canada'"
        assert validate_sql_query(safe_query) == True

    def test_validate_sql_query_dangerous_drop(self):
        """Test that dangerous DROP queries are rejected"""
        dangerous_query = "DROP TABLE customers"
        assert validate_sql_query(dangerous_query) == False

    def test_validate_sql_query_empty(self):
        """Test that empty queries are rejected"""
        assert validate_sql_query("") == False
        assert validate_sql_query("   ") == False

    def test_validate_sql_query_must_start_with_select(self):
        """Test that queries must start with SELECT"""
        invalid_query = "UPDATE customers SET name = 'Test'"
        assert validate_sql_query(invalid_query) == False

    @patch('app.database.sqlite3.connect')
    def test_execute_query_success(self, mock_connect):
        """Test successful query execution"""
        # Mock the connection and cursor
        mock_conn = MagicMock()
        mock_connect.return_value = mock_conn

        # Mock pandas read_sql_query
        with patch('pandas.read_sql_query') as mock_read:
            mock_df = pd.DataFrame({'name': ['Alice', 'Bob']})
            mock_read.return_value = mock_df

            result = execute_query("SELECT * FROM test")

            assert result is not None
            assert len(result) == 2
            mock_read.assert_called_once()

    @patch('app.database.sqlite3.connect')
    def test_execute_query_failure(self, mock_connect):
        """Test query execution failure"""
        mock_conn = MagicMock()
        mock_connect.return_value = mock_conn

        with patch('pandas.read_sql_query', side_effect=Exception("DB Error")):
            result = execute_query("SELECT * FROM test")
            assert result is None

    @patch('app.database.sqlite3.connect')
    def test_get_table_schema(self, mock_connect):
        """Test getting database schema"""
        mock_conn = MagicMock()
        mock_connect.return_value = mock_conn

        # Mock the schema queries
        with patch('pandas.read_sql_query') as mock_read:
            # Mock tables query
            tables_df = pd.DataFrame({'name': ['customers', 'invoices']})
            # Mock columns query
            columns_df = pd.DataFrame({'name': ['id', 'name', 'email']})

            mock_read.side_effect = [tables_df, columns_df, columns_df]

            schema = get_table_schema()

            assert 'customers' in schema
            assert 'invoices' in schema
            assert schema['customers'] == ['id', 'name', 'email']


query = TestDatabase()
query.test_validate_sql_query_safe_select()