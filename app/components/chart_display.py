"""
Chart display component for visualizations
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from typing import Dict, Any

def render_chart_display(chart_data: Dict[str, Any]):
    """
    Render the chart based on chart data

    Args:
        chart_data: Dictionary containing chart configuration
    """
    st.subheader("📈 Visualization")

    chart_type = chart_data.get("type", "bar")

    try:
        if chart_type == "bar":
            _render_bar_chart(chart_data)
        elif chart_type == "pie":
            _render_pie_chart(chart_data)
        elif chart_type == "line":
            _render_line_chart(chart_data)
        else:
            st.error(f"Unsupported chart type: {chart_type}")

    except Exception as e:
        st.error(f"Error rendering chart: {str(e)}")

def _render_bar_chart(chart_data: Dict[str, Any]):
    """Render a bar chart"""
    fig = px.bar(
        x=chart_data["x"],
        y=chart_data["y"],
        title=chart_data.get("title", "Bar Chart"),
        labels={
            "x": chart_data.get("x_label", "X"),
            "y": chart_data.get("y_label", "Y")
        }
    )

    fig.update_layout(
        xaxis_title=chart_data.get("x_label", ""),
        yaxis_title=chart_data.get("y_label", "")
    )

    st.plotly_chart(fig, use_container_width=True)

def _render_pie_chart(chart_data: Dict[str, Any]):
    """Render a pie chart"""
    fig = px.pie(
        values=chart_data["values"],
        names=chart_data["labels"],
        title=chart_data.get("title", "Pie Chart")
    )

    fig.update_traces(textposition='inside', textinfo='percent+label')

    st.plotly_chart(fig, use_container_width=True)

def _render_line_chart(chart_data: Dict[str, Any]):
    """Render a line chart"""
    fig = px.line(
        x=chart_data["x"],
        y=chart_data["y"],
        title=chart_data.get("title", "Line Chart"),
        markers=True
    )

    fig.update_layout(
        xaxis_title=chart_data.get("x_label", ""),
        yaxis_title=chart_data.get("y_label", "")
    )

    st.plotly_chart(fig, use_container_width=True)