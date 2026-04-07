"""
Prompt templates for LLM interactions
"""

from langchain_core.prompts import PromptTemplate

def get_sql_generation_prompt() -> PromptTemplate:
    """Get the prompt template for SQL generation"""
    template = """
You are an expert SQL developer. Convert the following natural language query into a valid SQLite SQL query.

Database Schema:
{schema}

Natural Language Query: {query}

Instructions:
1. Generate only the SQL query, no explanations
2. Use proper SQLite syntax
3. Ensure the query is safe and read-only (SELECT only)
4. Use appropriate JOINs when needed
5. Handle aggregations correctly
6. Use proper table and column names from the schema
7. Limit results to reasonable amounts (use LIMIT if appropriate)

SQL Query:
"""

    return PromptTemplate(
        input_variables=["schema", "query"],
        template=template
    )

def get_query_analysis_prompt() -> PromptTemplate:
    """Get the prompt template for query analysis"""
    template = """
Analyze the following natural language query and determine if it would benefit from visualization.

Query: {query}
Generated SQL: {sql}

Consider:
- Does this query produce aggregate data?
- Does it compare multiple categories?
- Does it show trends over time?
- Does it display distributions or proportions?

Answer with YES or NO, followed by the reasoning.
"""

    return PromptTemplate(
        input_variables=["query", "sql"],
        template=template
    )

def get_chart_type_prompt() -> PromptTemplate:
    """Get the prompt template for chart type selection"""
    template = """
Based on the query and data structure, recommend the best chart type.

Query: {query}
SQL: {sql}
Available Columns: {columns}

Chart Types:
- bar: Comparisons, counts, categories
- pie: Proportions, percentages, distributions
- line: Trends, time series, continuous data

Return only the chart type and brief explanation.
"""

    return PromptTemplate(
        input_variables=["query", "sql", "columns"],
        template=template
    )

def get_error_explanation_prompt() -> PromptTemplate:
    """Get the prompt template for explaining SQL errors"""
    template = """
The following SQL query failed to execute:

Query: {sql}
Error: {error}

Please explain what went wrong and suggest a corrected version of the query.

Keep the explanation concise and provide the corrected SQL.
"""

    return PromptTemplate(
        input_variables=["sql", "error"],
        template=template
    )