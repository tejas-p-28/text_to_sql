# System Architecture

## Overview

The Text-to-SQL application is built using a modular architecture that separates concerns into distinct layers. The system converts natural language queries to SQL, executes them against a SQLite database, and optionally generates visualizations.

## Architecture Diagram

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Streamlit UI  │────│  Query Processor│────│      LLM        │
│                 │    │                 │    │  (OpenAI)       │
│ • User Input    │    │ • Text → SQL    │    │                 │
│ • Results Table │    │ • Validation    │    │ • SQL Generation│
│ • Charts        │    │ • Execution     │    │ • Chart Analysis│
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                    ┌─────────────────┐
                    │   Database      │
                    │   (SQLite)      │
                    │                 │
                    │ • Chinook DB    │
                    │ • Query Exec    │
                    │ • Schema Info   │
                    └─────────────────┘
```

## Component Architecture

### 1. Presentation Layer (UI)

**Location:** `app/components/`
**Technology:** Streamlit

#### Components:
- **query_input.py**: User input interface with example queries
- **result_table.py**: Data display with SQL query viewer and CSV export
- **chart_display.py**: Chart rendering using Plotly

**Responsibilities:**
- User interaction
- Data visualization
- Input validation
- Results presentation

### 2. Application Layer (Business Logic)

**Location:** `app/`
**Technology:** Python + LangChain

#### Core Modules:
- **main.py**: Application entry point and orchestration
- **query_processor.py**: Main processing pipeline
- **llm.py**: LLM integration and prompt engineering
- **visualization.py**: Chart data generation
- **config.py**: Configuration management

**Responsibilities:**
- Query processing orchestration
- LLM interaction
- Data transformation
- Error handling

### 3. Data Access Layer

**Location:** `app/database.py`
**Technology:** SQLite + pandas

**Responsibilities:**
- Database connections
- Query execution
- Schema introspection
- SQL validation

### 4. Utility Layer

**Location:** `app/utils/`
**Technology:** Python

#### Utilities:
- **sql_validator.py**: SQL safety validation
- **data_processor.py**: Data formatting and analysis
- **prompt_templates.py**: LLM prompt management

**Responsibilities:**
- Data validation
- Helper functions
- Template management

## Data Flow

### Query Processing Pipeline

1. **User Input** → `query_input.render_query_input()`
2. **Query Processing** → `query_processor.process_query()`
   - SQL Generation → `llm.generate_sql_query()`
   - Validation → `database.validate_sql_query()`
   - Execution → `database.execute_query()`
   - Chart Decision → `llm.should_generate_chart()`
   - Chart Generation → `visualization.generate_chart_data()`
3. **Results Display** → UI Components
   - Table → `result_table.render_result_table()`
   - Chart → `chart_display.render_chart_display()`

### Error Handling Flow

```
User Query → Validation → Processing → Success
     ↓            ↓            ↓
   Error      Invalid      Exception
   Message    Message      Handling
```

## Design Patterns

### 1. Facade Pattern
- `query_processor.py` provides a simple interface to complex subsystems

### 2. Strategy Pattern
- Different chart types in `visualization.py`
- Different LLM prompts in `prompt_templates.py`

### 3. Factory Pattern
- Chart data generation based on type
- LLM initialization based on configuration

### 4. Repository Pattern
- `database.py` abstracts data access operations

## Security Considerations

### Input Validation
- SQL injection prevention through parameterized queries
- LLM prompt sanitization
- Input length limits

### Data Protection
- Read-only database operations
- No sensitive data storage
- Environment variable management

### API Security
- OpenAI API key protection
- Rate limiting considerations
- Error message sanitization

## Performance Optimizations

### Caching
- LLM responses (optional)
- Database connections
- Schema information

### Asynchronous Processing
- Non-blocking UI updates
- Background query execution (future enhancement)

### Memory Management
- DataFrame size limits
- Connection pooling
- Resource cleanup

## Scalability Considerations

### Horizontal Scaling
- Stateless application design
- External database support
- Load balancer compatibility

### Vertical Scaling
- Memory optimization
- Query result pagination
- Background processing queues

## Testing Strategy

### Unit Tests
- Individual function testing
- Mock external dependencies
- Edge case coverage

### Integration Tests
- End-to-end query processing
- Database operations
- LLM integration

### UI Tests
- Component rendering
- User interaction flows
- Error state handling

## Deployment Architecture

### Development
- Local SQLite database
- Direct file access
- Debug logging

### Production
- Cloud database (optional)
- Environment-based configuration
- Structured logging
- Monitoring integration

## Future Enhancements

### Potential Extensions
- Multiple database support
- Advanced chart types
- Query history and favorites
- User authentication
- API endpoints for programmatic access
- Batch query processing
- Custom database schema upload