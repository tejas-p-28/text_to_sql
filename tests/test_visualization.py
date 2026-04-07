"""
Tests for visualization utilities
"""

import pytest
import pandas as pd
from app.visualization import generate_chart_data, _generate_bar_chart_data, _generate_pie_chart_data, _generate_line_chart_data

class TestVisualization:
    """Test visualization operations"""

    def test_generate_chart_data_bar(self):
        """Test bar chart data generation"""
        df = pd.DataFrame({
            'category': ['A', 'B', 'C'],
            'value': [10, 20, 30]
        })

        result = generate_chart_data(df, "bar")

        assert result is not None
        assert result['type'] == "bar"
        assert result['x'] == ['A', 'B', 'C']
        assert result['y'] == [10, 20, 30]
        assert result['x_label'] == "category"
        assert result['y_label'] == "value"

    def test_generate_chart_data_pie(self):
        """Test pie chart data generation"""
        df = pd.DataFrame({
            'category': ['A', 'B', 'C'],
            'value': [10, 20, 30]
        })

        result = generate_chart_data(df, "pie")

        assert result is not None
        assert result['type'] == "pie"
        assert result['labels'] == ['A', 'B', 'C']
        assert result['values'] == [10, 20, 30]

    def test_generate_chart_data_line(self):
        """Test line chart data generation"""
        df = pd.DataFrame({
            'time': ['2023-01', '2023-02', '2023-03'],
            'value': [10, 20, 30]
        })

        result = generate_chart_data(df, "line")

        assert result is not None
        assert result['type'] == "line"
        assert result['x'] == ['2023-01', '2023-02', '2023-03']
        assert result['y'] == [10, 20, 30]

    def test_generate_chart_data_empty_dataframe(self):
        """Test chart generation with empty DataFrame"""
        df = pd.DataFrame()

        result = generate_chart_data(df, "bar")

        assert result == {}

    def test_generate_chart_data_single_column(self):
        """Test chart generation with single column DataFrame"""
        df = pd.DataFrame({'value': [1, 2, 3]})

        result = generate_chart_data(df, "bar")

        assert result is not None
        assert result['type'] == "bar"
        assert result['x'] == [0, 1, 2]  # Index becomes x
        assert result['y'] == [1, 2, 3]

    def test_generate_bar_chart_data(self):
        """Test bar chart data generation directly"""
        df = pd.DataFrame({
            'x_col': ['A', 'B'],
            'y_col': [1, 2]
        })

        result = _generate_bar_chart_data(df)

        assert result['type'] == "bar"
        assert result['x'] == ['A', 'B']
        assert result['y'] == [1, 2]
        assert "Bar Chart" in result['title']

    def test_generate_pie_chart_data(self):
        """Test pie chart data generation directly"""
        df = pd.DataFrame({
            'labels': ['A', 'B'],
            'values': [1, 2]
        })

        result = _generate_pie_chart_data(df)

        assert result['type'] == "pie"
        assert result['labels'] == ['A', 'B']
        assert result['values'] == [1, 2]
        assert "Pie Chart" in result['title']

    def test_generate_line_chart_data(self):
        """Test line chart data generation directly"""
        df = pd.DataFrame({
            'x_col': ['2023-01', '2023-02'],
            'y_col': [1, 2]
        })

        result = _generate_line_chart_data(df)

        assert result['type'] == "line"
        assert result['x'] == ['2023-01', '2023-02']
        assert result['y'] == [1, 2]
        assert "Line Chart" in result['title']

    def test_generate_chart_data_invalid_type(self):
        """Test chart generation with invalid chart type"""
        df = pd.DataFrame({
            'col1': [1, 2],
            'col2': [3, 4]
        })

        result = generate_chart_data(df, "invalid")

        # Should default to bar chart
        assert result is not None
        assert result['type'] == "bar"