"""
Query processing logic for text-to-SQL conversion
"""

from typing import Dict, Any, Optional
import pandas as pd
from llm import generate_sql_query, should_generate_chart, determine_chart_type
from database import execute_query, validate_sql_query
from visualization import generate_chart_data

# Demo queries for when OpenAI API is not available
DEMO_QUERIES = {
    "show all customers": {
        "sql": "SELECT CustomerId, FirstName, LastName, Country FROM customers LIMIT 10",
        "description": "Show first 10 customers"
    },
    "top 5 tracks": {
        "sql": "SELECT t.Name as Track, ar.Name as Artist, COUNT(il.Quantity) as Sales FROM tracks t JOIN albums al ON t.AlbumId = al.AlbumId JOIN artists ar ON al.ArtistId = ar.ArtistId JOIN invoice_lines il ON t.TrackId = il.TrackId GROUP BY t.TrackId ORDER BY Sales DESC LIMIT 5",
        "description": "Top 5 best-selling tracks"
    },
    "sales by country": {
        "sql": "SELECT c.Country, COUNT(i.InvoiceId) as Invoices, ROUND(SUM(i.Total), 2) as TotalSales FROM customers c JOIN invoices i ON c.CustomerId = i.CustomerId GROUP BY c.Country ORDER BY TotalSales DESC",
        "description": "Total sales by country"
    },
    "genre distribution": {
        "sql": "SELECT g.Name as Genre, COUNT(t.TrackId) as Tracks FROM genres g JOIN tracks t ON g.GenreId = t.GenreId GROUP BY g.GenreId ORDER BY Tracks DESC LIMIT 10",
        "description": "Track count by genre"
    }
}

def process_query(natural_language_query: str, use_demo: bool = False) -> Optional[Dict[str, Any]]:
    """
    Process a natural language query and return results

    Args:
        natural_language_query: The user's natural language query
        use_demo: If True, use demo queries instead of LLM

    Returns:
        dict: {
            "sql_query": str,
            "data": pd.DataFrame,
            "chart_data": dict (optional)
        }
    """
    try:
        # Check if this is a demo query
        query_lower = natural_language_query.lower().strip()
        if use_demo or query_lower in DEMO_QUERIES:
            return _process_demo_query(query_lower)

        # Generate SQL from natural language
        sql_query = generate_sql_query(natural_language_query)

        # Validate the SQL query for safety
        if not validate_sql_query(sql_query):
            raise ValueError("Generated SQL query contains potentially unsafe operations")

        # Execute the query
        data = execute_query(sql_query)

        if data is None or data.empty:
            return None

        result = {
            "sql_query": sql_query,
            "data": data
        }

        # Check if chart should be generated
        if should_generate_chart(natural_language_query, sql_query):
            chart_type = determine_chart_type(
                natural_language_query,
                sql_query,
                data.columns.tolist()
            )
            chart_data = generate_chart_data(data, chart_type)
            if chart_data:
                result["chart_data"] = chart_data

        return result

    except Exception as e:
        # Handle specific OpenAI API errors
        error_message = str(e).lower()

        if "insufficient_quota" in error_message or "quota" in error_message:
            raise Exception(
                "OpenAI API Quota Exceeded: You've reached your usage limit. "
                "Please check your OpenAI account billing or upgrade your plan. "
                "Visit https://platform.openai.com/account/billing to manage your quota."
            )
        elif "rate limit" in error_message:
            raise Exception(
                "OpenAI API Rate Limit: Too many requests. Please wait a moment and try again."
            )
        elif "invalid api key" in error_message or "authentication" in error_message:
            raise Exception(
                "OpenAI API Key Invalid: Please check your API key in the .env file."
            )
        elif "model not found" in error_message:
            raise Exception(
                "OpenAI Model Error: The specified model is not available. Please check your configuration."
            )
        else:
            # Re-raise other exceptions with a generic message
            raise Exception(f"Error processing query: {str(e)}")

def _process_demo_query(query_key: str) -> Optional[Dict[str, Any]]:
    """Process a demo query without using the LLM"""
    # Find the best matching demo query
    demo_query = None
    for key, data in DEMO_QUERIES.items():
        if key in query_key or any(word in query_key for word in key.split()):
            demo_query = data
            break

    if not demo_query:
        # Default to first demo query
        demo_query = list(DEMO_QUERIES.values())[0]

    # Execute the demo query
    data = execute_query(demo_query["sql"])

    if data is None or data.empty:
        return None

    result = {
        "sql_query": demo_query["sql"],
        "data": data,
        "is_demo": True,
        "demo_description": demo_query["description"]
    }

    # Add chart data for demo queries that benefit from visualization
    if "sales by country" in query_key:
        chart_data = generate_chart_data(data, "bar")
        if chart_data:
            result["chart_data"] = chart_data
    elif "genre distribution" in query_key:
        chart_data = generate_chart_data(data, "pie")
        if chart_data:
            result["chart_data"] = chart_data

    return result