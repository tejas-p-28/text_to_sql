"""
Text-to-SQL Application
Main Streamlit application entry point
"""

import streamlit as st
from components.query_input import render_query_input
from components.result_table import render_result_table
from components.chart_display import render_chart_display
from query_processor import process_query
from config import load_config

# Load configuration
config = load_config()

def main():
    """Main application function"""
    st.set_page_config(
        page_title="Text-to-SQL Query Assistant",
        page_icon="🔍",
        layout="wide"
    )

    st.title("🔍 Text-to-SQL Query Assistant")
    st.markdown("Convert natural language queries to SQL and visualize results")

    # Add demo mode toggle
    col1, col2 = st.columns([3, 1])
    with col2:
        use_demo = st.checkbox("Demo Mode", help="Use pre-built queries without OpenAI API")

    if use_demo:
        st.info("🔧 **Demo Mode Enabled**: Using pre-built queries. No OpenAI API required!")

    # Query input section
    query = render_query_input()

    if query:
        with st.spinner("Processing your query..."):
            try:
                # Process the query
                result = process_query(query, use_demo=use_demo)

                if result:
                    # Display results
                    col1, col2 = st.columns([2, 1])

                    with col1:
                        render_result_table(result["data"], result["sql_query"])

                        # Show demo info if applicable
                        if result.get("is_demo"):
                            st.success(f"✅ **Demo Query Used**: {result['demo_description']}")

                    with col2:
                        if result.get("chart_data"):
                            render_chart_display(result["chart_data"])
                        elif not use_demo:
                            st.info("💡 **Tip**: Try queries with aggregations (COUNT, SUM, etc.) to see charts!")

                else:
                    st.error("Unable to process the query. Please try rephrasing.")

            except Exception as e:
                error_msg = str(e)

                # Handle specific error types with helpful messages
                if "Quota Exceeded" in error_msg:
                    st.error("🚫 **OpenAI API Quota Exceeded**")
                    st.warning("""
                    **What happened?** You've reached your OpenAI API usage limit.

                    **Solutions:**
                    1. Check your OpenAI billing: https://platform.openai.com/account/billing
                    2. Upgrade your plan or add credits
                    3. Try **Demo Mode** (check the box above) to test without API calls
                    """)
                elif "Rate Limit" in error_msg:
                    st.error("⏱️ **API Rate Limit Reached**")
                    st.info("Please wait a moment and try again. OpenAI limits request frequency.")
                elif "API Key Invalid" in error_msg:
                    st.error("🔑 **Invalid API Key**")
                    st.warning("Please check your OpenAI API key in the `.env` file.")
                else:
                    st.error(f"❌ **Error**: {error_msg}")

                # Suggest demo mode as fallback
                if not use_demo:
                    st.info("💡 **Try Demo Mode**: Enable the checkbox above to test with pre-built queries!")

    # Footer
    st.markdown("---")
    st.markdown("*Built with Streamlit and LangChain*")

if __name__ == "__main__":
    main()