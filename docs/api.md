# API Documentation

## Overview
This document describes the internal API and module structure of the Text-to-SQL application.

## Core Modules

### app.main
Main Streamlit application entry point.

**Functions:**
- `main()`: Main application function that orchestrates the UI flow

### app.config
Configuration management.

**Functions:**
- `load_config()`: Load configuration from environment variables

**Configuration Options:**
- `openai_api_key`: OpenAI API key
- `database_path`: Path to SQLite database
- `debug`: Debug mode flag
- `max_tokens`: Maximum tokens for LLM responses
- `model_name`: OpenAI model to use

### app.database
Database utilities for SQLite operations.

**Functions:**
- `get_db_connection(db_path)`: Create database connection
- `execute_query(sql_query, db_path)`: Execute SQL query and return DataFrame
- `get_table_schema(db_path)`: Get database schema information
- `validate_sql_query(sql_query)`: Basic SQL safety validation

### app.llm
LLM integration using LangChain and OpenAI.

**Functions:**
- `initialize_llm()`: Initialize ChatOpenAI instance
- `generate_sql_query(natural_language_query)`: Convert text to SQL
- `should_generate_chart(query, sql)`: Determine if chart is needed
- `determine_chart_type(query, sql, columns)`: Select appropriate chart type

### app.query_processor
Main query processing logic.

**Functions:**
- `process_query(natural_language_query)`: Complete query processing pipeline

**Returns:**
```python
{
    "sql_query": str,
    "data": pd.DataFrame,
    "chart_data": dict  # Optional
}
```

### app.visualization
Chart generation utilities.

**Functions:**
- `generate_chart_data(data, chart_type)`: Generate chart data dictionary
- `get_supported_chart_types()`: Return list of supported chart types

**Supported Chart Types:**
- `bar`: Bar charts for comparisons
- `pie`: Pie charts for proportions
- `line`: Line charts for trends

## UI Components (app.components)

### query_input
User input interface.

**Functions:**
- `render_query_input()`: Render query input form

### result_table
Results display.

**Functions:**
- `render_result_table(data, sql_query)`: Display results table and SQL

### chart_display
Chart visualization.

**Functions:**
- `render_chart_display(chart_data)`: Render appropriate chart

## Utilities (app.utils)

### sql_validator
SQL query validation.

**Functions:**
- `validate_sql_query(sql_query)`: Check query safety
- `sanitize_sql_query(sql_query)`: Clean potentially dangerous elements
- `extract_table_names(sql_query)`: Extract table names from query

### data_processor
Data formatting utilities.

**Functions:**
- `format_dataframe_for_display(df)`: Format DataFrame for UI
- `get_dataframe_summary(df)`: Generate DataFrame statistics
- `detect_data_types(df)`: Infer column data types
- `prepare_data_for_chart(df, x_col, y_col)`: Prepare data for visualization

### prompt_templates
LLM prompt templates.

**Functions:**
- `get_sql_generation_prompt()`: SQL generation prompt
- `get_query_analysis_prompt()`: Query analysis prompt
- `get_chart_type_prompt()`: Chart type selection prompt
- `get_error_explanation_prompt()`: Error explanation prompt

## Data Flow

1. User inputs natural language query
2. `query_processor.process_query()` orchestrates the flow:
   - `llm.generate_sql_query()` converts text to SQL
   - `database.validate_sql_query()` checks safety
   - `database.execute_query()` runs the SQL
   - `llm.should_generate_chart()` determines if visualization needed
   - `visualization.generate_chart_data()` creates chart data
3. UI components display results and charts

## Error Handling

All modules include comprehensive error handling:
- Database connection failures
- Invalid SQL generation
- LLM API errors
- Chart generation failures

Errors are logged and user-friendly messages are displayed in the UI.