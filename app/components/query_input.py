"""
Query input component for user interaction
"""

import streamlit as st

def render_query_input() -> str:
    """
    Render the query input interface

    Returns:
        str: The user's natural language query
    """
    st.subheader("Enter Your Query")

    # Query input area
    query = st.text_area(
        "Natural Language Query",
        placeholder="Example: Show me the total sales by country",
        height=100,
        help="Enter your question in plain English and I'll convert it to SQL"
    )

    # Example queries
    with st.expander("📝 Example Queries"):
        st.markdown("**Try these example queries:**")
        st.markdown("""
        - "Show me all customers from Canada"
        - "What are the top 5 best-selling tracks?"
        - "How many albums does each artist have?"
        - "Show total sales by genre"
        - "List all invoices from 2020"
        """)

        st.markdown("**Demo Mode Queries (no API required):**\n"
                   "- \"show all customers\"\n"
                   "- \"top 5 tracks\"\n"
                   "- \"sales by country\"\n"
                   "- \"genre distribution\"")

    # Submit button
    submit_button = st.button("🔍 Generate SQL & Execute", type="primary")

    if submit_button and query.strip():
        return query.strip()

    return ""