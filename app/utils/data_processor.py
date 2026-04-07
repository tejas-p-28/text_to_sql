"""
Data processing utilities for query results
"""

import pandas as pd
from typing import Dict, Any, Optional

def format_dataframe_for_display(df: pd.DataFrame) -> pd.DataFrame:
    """
    Format DataFrame for better display in Streamlit

    Args:
        df: Input DataFrame

    Returns:
        pd.DataFrame: Formatted DataFrame
    """
    # Create a copy to avoid modifying original
    formatted_df = df.copy()

    # Format numeric columns
    for col in formatted_df.select_dtypes(include=['float64', 'float32']):
        formatted_df[col] = formatted_df[col].round(2)

    # Format datetime columns
    for col in formatted_df.select_dtypes(include=['datetime64']):
        formatted_df[col] = formatted_df[col].dt.strftime('%Y-%m-%d %H:%M:%S')

    return formatted_df

def get_dataframe_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Generate summary statistics for DataFrame

    Args:
        df: Input DataFrame

    Returns:
        dict: Summary information
    """
    summary = {
        "row_count": len(df),
        "column_count": len(df.columns),
        "columns": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "memory_usage": df.memory_usage(deep=True).sum()
    }

    # Add numeric column statistics
    numeric_cols = df.select_dtypes(include=['number']).columns
    if len(numeric_cols) > 0:
        summary["numeric_summary"] = df[numeric_cols].describe().round(2).to_dict()

    return summary

def detect_data_types(df: pd.DataFrame) -> Dict[str, str]:
    """
    Detect appropriate data types for visualization

    Args:
        df: Input DataFrame

    Returns:
        dict: Column types mapping
    """
    type_mapping = {}

    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            # Check if it's likely a count/amount vs continuous
            unique_ratio = df[col].nunique() / len(df)
            if unique_ratio < 0.1:  # Less than 10% unique values
                type_mapping[col] = "categorical_numeric"
            else:
                type_mapping[col] = "continuous"
        elif pd.api.types.is_datetime64_any_dtype(df[col]):
            type_mapping[col] = "datetime"
        else:
            type_mapping[col] = "categorical"

    return type_mapping

def prepare_data_for_chart(df: pd.DataFrame, x_col: str = None, y_col: str = None) -> Dict[str, Any]:
    """
    Prepare data for charting by selecting appropriate columns

    Args:
        df: Input DataFrame
        x_col: Preferred x-axis column
        y_col: Preferred y-axis column

    Returns:
        dict: Prepared chart data
    """
    if df.empty:
        return {}

    # Auto-select columns if not specified
    if not x_col or not y_col:
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()

        if len(numeric_cols) >= 2:
            x_col = x_col or numeric_cols[0]
            y_col = y_col or numeric_cols[1]
        elif len(numeric_cols) == 1:
            # For single numeric column, create index for x
            df = df.copy()
            df['_index'] = range(len(df))
            x_col = '_index'
            y_col = numeric_cols[0]
        else:
            # No numeric columns, use first two columns
            x_col = df.columns[0]
            y_col = df.columns[1] if len(df.columns) > 1 else df.columns[0]

    return {
        "x_data": df[x_col].tolist(),
        "y_data": df[y_col].tolist(),
        "x_label": str(x_col),
        "y_label": str(y_col)
    }