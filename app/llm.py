"""
LLM integration for text-to-SQL conversion using LangChain
"""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from config import load_config
from database import get_table_schema
from utils.prompt_templates import get_sql_generation_prompt

config = load_config()

def initialize_llm():
    """Initialize the LLM with configuration"""
    return ChatOpenAI(
        model_name=config["model_name"],
        openai_api_key=config["openai_api_key"],
        max_tokens=config["max_tokens"],
        temperature=0  # Low temperature for consistent SQL generation
    )

def generate_sql_query(natural_language_query: str) -> str:
    """Convert natural language query to SQL using LLM"""
    try:
        llm = initialize_llm()

        # Get database schema
        schema = get_table_schema()

        # Create the prompt
        prompt = get_sql_generation_prompt()

        # Create chain using pipe operator (LangChain 1.x style)
        chain = prompt | llm

        # Generate SQL
        result = chain.invoke({
            "query": natural_language_query,
            "schema": str(schema)
        })

        return result.content.strip()
    except Exception as e:
        # Re-raise with more context
        raise Exception(f"Failed to generate SQL query: {str(e)}")

def should_generate_chart(natural_language_query: str, sql_query: str) -> bool:
    """Determine if a chart should be generated based on the query"""
    try:
        llm = initialize_llm()

        chart_prompt = PromptTemplate(
            input_variables=["query", "sql"],
            template="""
            Based on the natural language query and generated SQL, determine if a chart/visualization would be helpful.

            Natural Language Query: {query}
            Generated SQL: {sql}

            Consider:
            - Aggregation queries (COUNT, SUM, AVG, etc.)
            - GROUP BY clauses
            - Time series data
            - Comparisons between categories
            - Distribution analysis

            Answer only with 'YES' or 'NO' and a brief reason.
            """
        )

        # Create chain using pipe operator (LangChain 1.x style)
        chain = chart_prompt | llm
        result = chain.invoke({
            "query": natural_language_query,
            "sql": sql_query
        })

        return "YES" in result.content.upper()
    except Exception as e:
        # If LLM fails, default to no chart
        print(f"Warning: Could not determine chart requirement: {e}")
        return False

def determine_chart_type(natural_language_query: str, sql_query: str, data_columns: list) -> str:
    """Determine the appropriate chart type based on query and data"""
    try:
        llm = initialize_llm()

        chart_type_prompt = PromptTemplate(
            input_variables=["query", "sql", "columns"],
            template="""
            Based on the query, SQL, and available data columns, determine the best chart type.

            Natural Language Query: {query}
            Generated SQL: {sql}
            Data Columns: {columns}

            Available chart types:
            - bar: For comparing categories or showing counts
            - pie: For showing proportions or percentages
            - line: For time series or trends

            Return only the chart type (bar, pie, or line) and a brief explanation.
            """
        )

        # Create chain using pipe operator (LangChain 1.x style)
        chain = chart_type_prompt | llm
        result = chain.invoke({
            "query": natural_language_query,
            "sql": sql_query,
            "columns": str(data_columns)
        })

        # Extract chart type from response
        result_lower = result.content.lower()
        if "bar" in result_lower:
            return "bar"
        elif "pie" in result_lower:
            return "pie"
        elif "line" in result_lower:
            return "line"
        else:
            return "bar"  # Default fallback
    except Exception as e:
        # If LLM fails, default to bar chart
        print(f"Warning: Could not determine chart type: {e}")
        return "bar"