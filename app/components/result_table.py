"""
Result table component for displaying query results
"""

import streamlit as st
import pandas as pd

def render_result_table(data: pd.DataFrame, sql_query: str):
    """
    Render the results table and SQL query

    Args:
        data: Query result DataFrame
        sql_query: Generated SQL query
    """
    st.subheader("📊 Query Results")

    # Display SQL query
    with st.expander("🔍 Generated SQL Query"):
        st.code(sql_query, language="sql")

    # Display results info
    st.markdown(f"**Found {len(data)} rows, {len(data.columns)} columns**")

    # Display the data table
    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True
    )

    # Download button
    csv = data.to_csv(index=False)
    st.download_button(
        label="📥 Download Results as CSV",
        data=csv,
        file_name="query_results.csv",
        mime="text/csv",
        key="download_csv"
    )