"""
Tests for LLM integration
"""

import pytest
from unittest.mock import patch, MagicMock
from app.llm import generate_sql_query, should_generate_chart, determine_chart_type

class TestLLM:
    """Test LLM operations"""

    @patch('app.llm.initialize_llm')
    @patch('app.llm.get_table_schema')
    def test_generate_sql_query(self, mock_schema, mock_init_llm):
        """Test SQL query generation"""
        # Mock the LLM
        mock_llm = MagicMock()
        mock_init_llm.return_value = mock_llm

        # Mock schema
        mock_schema.return_value = {'customers': ['id', 'name']}

        # Mock chain run
        with patch('app.llm.LLMChain') as mock_chain_class:
            mock_chain = MagicMock()
            mock_chain.run.return_value = "SELECT * FROM customers"
            mock_chain_class.return_value = mock_chain

            result = generate_sql_query("Show all customers")

            assert result == "SELECT * FROM customers"
            mock_chain.run.assert_called_once()

    @patch('app.llm.initialize_llm')
    def test_should_generate_chart_yes(self, mock_init_llm):
        """Test chart generation decision - yes"""
        mock_llm = MagicMock()
        mock_init_llm.return_value = mock_llm

        with patch('app.llm.LLMChain') as mock_chain_class:
            mock_chain = MagicMock()
            mock_chain.run.return_value = "YES - This shows sales by category"
            mock_chain_class.return_value = mock_chain

            result = should_generate_chart("Show sales by category", "SELECT category, SUM(sales) FROM sales GROUP BY category")

            assert result == True

    @patch('app.llm.initialize_llm')
    def test_should_generate_chart_no(self, mock_init_llm):
        """Test chart generation decision - no"""
        mock_llm = MagicMock()
        mock_init_llm.return_value = mock_llm

        with patch('app.llm.LLMChain') as mock_chain_class:
            mock_chain = MagicMock()
            mock_chain.run.return_value = "NO - This is just a list"
            mock_chain_class.return_value = mock_chain

            result = should_generate_chart("Show customer names", "SELECT name FROM customers")

            assert result == False

    @patch('app.llm.initialize_llm')
    def test_determine_chart_type_bar(self, mock_init_llm):
        """Test chart type determination - bar"""
        mock_llm = MagicMock()
        mock_init_llm.return_value = mock_llm

        with patch('app.llm.LLMChain') as mock_chain_class:
            mock_chain = MagicMock()
            mock_chain.run.return_value = "bar - This compares categories"
            mock_chain_class.return_value = mock_chain

            result = determine_chart_type("Compare sales", "SELECT category, sales FROM data", ['category', 'sales'])

            assert result == "bar"

    @patch('app.llm.initialize_llm')
    def test_determine_chart_type_pie(self, mock_init_llm):
        """Test chart type determination - pie"""
        mock_llm = MagicMock()
        mock_init_llm.return_value = mock_llm

        with patch('app.llm.LLMChain') as mock_chain_class:
            mock_chain = MagicMock()
            mock_chain.run.return_value = "pie - This shows proportions"
            mock_chain_class.return_value = mock_chain

            result = determine_chart_type("Show distribution", "SELECT category, COUNT(*) FROM data GROUP BY category", ['category', 'count'])

            assert result == "pie"

    @patch('app.llm.initialize_llm')
    def test_determine_chart_type_line(self, mock_init_llm):
        """Test chart type determination - line"""
        mock_llm = MagicMock()
        mock_init_llm.return_value = mock_llm

        with patch('app.llm.LLMChain') as mock_chain_class:
            mock_chain = MagicMock()
            mock_chain.run.return_value = "line - This shows trends over time"
            mock_chain_class.return_value = mock_chain

            result = determine_chart_type("Show sales over time", "SELECT date, sales FROM data ORDER BY date", ['date', 'sales'])

            assert result == "line"