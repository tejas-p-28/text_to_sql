# Text-to-SQL Application
# A Streamlit-based application that converts natural language queries to SQL

## Features
- Natural language to SQL conversion using LLM
- Execute queries on SQLite database
- Display results in tables
- Generate visualizations (bar, pie, line charts) when appropriate
- **Demo Mode**: Test functionality without OpenAI API
- Built with Streamlit for easy deployment

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Set up environment variables in `.env`
3. Download Chinook database to `data/chinook.db`
4. Run the app: `streamlit run app/main.py`

## Usage
Enter natural language queries and get SQL results with optional visualizations.

### Demo Mode
If you don't have an OpenAI API key or have exceeded your quota, enable **Demo Mode** to test with pre-built queries:
- "show all customers"
- "top 5 tracks"
- "sales by country"
- "genre distribution"

## API Key Setup
Get your OpenAI API key from [OpenAI Platform](https://platform.openai.com/api-keys) and add it to `.env`:

```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

## Troubleshooting

### OpenAI API Quota Exceeded
- Check your billing: https://platform.openai.com/account/billing
- Use **Demo Mode** to test without API calls
- Upgrade your OpenAI plan

### Invalid API Key
- Verify your API key in `.env`
- Ensure it starts with `sk-`
- Check for extra spaces or characters