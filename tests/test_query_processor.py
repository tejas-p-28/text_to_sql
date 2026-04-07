"""
Tests for query processor
"""

import pytest
import pandas as pd
from unittest.mock import patch, MagicMock
from app.query_processor import process_query

class TestQueryProcessor:
    """Test query processing operations"""

    @patch('app.query_processor.generate_sql_query')
    @patch('app.query_processor.validate_sql_query')
    @patch('app.query_processor.execute_query')
    @patch('app.query_processor.should_generate_chart')
    def test_process_query_success_no_chart(self, mock_should_chart, mock_execute, mock_validate, mock_generate):
        """Test successful query processing without chart"""
        # Mock the dependencies
        mock_generate.return_value = "SELECT * FROM customers"
        mock_validate.return_value = True
        mock_df = pd.DataFrame({'name': ['Alice', 'Bob']})
        mock_execute.return_value = mock_df
        mock_should_chart.return_value = False

        result = process_query("Show all customers")

        assert result is not None
        assert 'sql_query' in result
        assert 'data' in result
        assert result['sql_query'] == "SELECT * FROM customers"
        assert len(result['data']) == 2
        assert 'chart_data' not in result

    @patch('app.query_processor.generate_sql_query')
    @patch('app.query_processor.validate_sql_query')
    @patch('app.query_processor.execute_query')
    @patch('app.query_processor.should_generate_chart')
    @patch('app.query_processor.determine_chart_type')
    @patch('app.query_processor.generate_chart_data')
    def test_process_query_success_with_chart(self, mock_gen_chart, mock_det_type, mock_should_chart,
                                             mock_execute, mock_validate, mock_generate):
        """Test successful query processing with chart"""
        # Mock the dependencies
        mock_generate.return_value = "SELECT category, SUM(sales) FROM sales GROUP BY category"
        mock_validate.return_value = True
        mock_df = pd.DataFrame({'category': ['A', 'B'], 'sales': [100, 200]})
        mock_execute.return_value = mock_df
        mock_should_chart.return_value = True
        mock_det_type.return_value = "bar"
        mock_gen_chart.return_value = {"type": "bar", "x": ["A", "B"], "y": [100, 200]}

        result = process_query("Show sales by category")

        assert result is not None
        assert 'chart_data' in result
        assert result['chart_data']['type'] == "bar"

    @patch('app.query_processor.generate_sql_query')
    @patch('app.query_processor.validate_sql_query')
    def test_process_query_invalid_sql(self, mock_validate, mock_generate):
        """Test query processing with invalid SQL"""
        mock_generate.return_value = "DROP TABLE customers"
        mock_validate.return_value = False

        result = process_query("Delete all customers")

        assert result is None

    @patch('app.query_processor.generate_sql_query')
    @patch('app.query_processor.validate_sql_query')
    @patch('app.query_processor.execute_query')
    def test_process_query_execution_failure(self, mock_execute, mock_validate, mock_generate):
        """Test query processing when execution fails"""
        mock_generate.return_value = "SELECT * FROM customers"
        mock_validate.return_value = True
        mock_execute.return_value = None

        result = process_query("Show customers")

        assert result is None

    @patch('app.query_processor.generate_sql_query')
    def test_process_query_generation_failure(self, mock_generate):
        """Test query processing when SQL generation fails"""
        mock_generate.side_effect = Exception("LLM Error")

        result = process_query("Show customers")

        assert result is None