"""
Visualization utilities for generating charts from query results
"""

from typing import Dict, Any, Optional, List
import pandas as pd

def generate_chart_data(data: pd.DataFrame, chart_type: str) -> Optional[Dict[str, Any]]:
    """
    Generate chart data based on DataFrame and chart type

    Args:
        data: Query result DataFrame
        chart_type: Type of chart ('bar', 'pie', 'line')

    Returns:
        dict: Chart data with x, y values and labels
    """
    if data.empty or len(data.columns) < 2:
        return None

    try:
        if chart_type == "bar":
            return _generate_bar_chart_data(data)
        elif chart_type == "pie":
            return _generate_pie_chart_data(data)
        elif chart_type == "line":
            return _generate_line_chart_data(data)
        else:
            return _generate_bar_chart_data(data)  # Default fallback

    except Exception as e:
        print(f"Error generating chart data: {e}")
        return None

def _generate_bar_chart_data(data: pd.DataFrame) -> Dict[str, Any]:
    """Generate bar chart data"""
    # Use first column as x-axis, second as y-axis
    x_col = data.columns[0]
    y_col = data.columns[1] if len(data.columns) > 1 else data.columns[0]

    return {
        "type": "bar",
        "x": data[x_col].tolist(),
        "y": data[y_col].tolist(),
        "x_label": str(x_col),
        "y_label": str(y_col),
        "title": f"{y_col} by {x_col}"
    }

def _generate_pie_chart_data(data: pd.DataFrame) -> Dict[str, Any]:
    """Generate pie chart data"""
    # For pie charts, we need categorical data and numeric values
    if len(data.columns) >= 2:
        # Assume first column is categories, second is values
        labels_col = data.columns[0]
        values_col = data.columns[1]
    else:
        # Single column - use as values, create generic labels
        labels_col = "Category"
        values_col = data.columns[0]
        data = data.copy()
        data[labels_col] = [f"Item {i+1}" for i in range(len(data))]

    return {
        "type": "pie",
        "labels": data[labels_col].tolist(),
        "values": data[values_col].tolist(),
        "title": f"Distribution of {values_col}"
    }

def _generate_line_chart_data(data: pd.DataFrame) -> Dict[str, Any]:
    """Generate line chart data"""
    # For line charts, assume time series or sequential data
    x_col = data.columns[0]
    y_col = data.columns[1] if len(data.columns) > 1 else data.columns[0]

    return {
        "type": "line",
        "x": data[x_col].tolist(),
        "y": data[y_col].tolist(),
        "x_label": str(x_col),
        "y_label": str(y_col),
        "title": f"{y_col} over {x_col}"
    }

def get_supported_chart_types() -> List[str]:
    """Return list of supported chart types"""
    return ["bar", "pie", "line"]