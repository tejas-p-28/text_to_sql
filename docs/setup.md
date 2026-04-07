# Setup Guide

## Prerequisites

- Python 3.8 or higher
- pip package manager
- Git (optional, for cloning)

## Installation

### 1. Clone or Download the Repository

```bash
git clone <repository-url>
cd text-to-sql-app
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the root directory:

```env
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Database Configuration
DATABASE_PATH=data/chinook.db

# Application Settings
DEBUG=True
MAX_TOKENS=1000
MODEL_NAME=gpt-3.5-turbo
```

**Note:** Get your OpenAI API key from [OpenAI Platform](https://platform.openai.com/api-keys)

### 5. Download the Database

Download the Chinook SQLite database:

```bash
# Download from the official source
curl -o data/chinook.db https://www.sqlitetutorial.net/wp-content/uploads/2018/03/chinook.db
```

Or manually download from: https://www.sqlitetutorial.net/wp-content/uploads/2018/03/chinook.zip
and extract `chinook.db` to the `data/` directory.

### 6. Run the Application

```bash
streamlit run app/main.py
```

The application will be available at `http://localhost:8501`

## Development Setup

### Install Development Dependencies

```bash
pip install -r requirements.txt
pip install pytest pytest-cov black flake8
```

### Run Tests

```bash
pytest
```

### Code Formatting

```bash
black app/ tests/
```

### Linting

```bash
flake8 app/ tests/
```

## Database Schema

The Chinook database includes the following tables:

- `artists`: Artist information
- `albums`: Album information
- `tracks`: Track information
- `genres`: Music genres
- `media_types`: Media types
- `playlists`: Playlist information
- `customers`: Customer information
- `invoices`: Invoice information
- `invoice_lines`: Invoice line items
- `employees`: Employee information

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**
   - Ensure your API key is correctly set in `.env`
   - Check that you have credits in your OpenAI account

2. **Database Connection Error**
   - Verify `chinook.db` exists in the `data/` directory
   - Check file permissions

3. **Import Errors**
   - Ensure you're in the correct virtual environment
   - Try reinstalling dependencies: `pip install -r requirements.txt`

4. **Streamlit Port Already in Use**
   - Kill existing Streamlit processes or use a different port:
   ```bash
   streamlit run app/main.py --server.port 8502
   ```

### Getting Help

- Check the logs in the terminal for error messages
- Review the API documentation in `docs/api.md`
- Run tests to identify issues: `pytest -v`

## Deployment

### Local Deployment

The application can run locally as described above.

### Cloud Deployment (Optional)

For production deployment, consider:

1. **Streamlit Cloud**: Deploy directly from GitHub
2. **Heroku**: Use the provided `requirements.txt`
3. **Docker**: Containerize the application

Example Dockerfile:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app/main.py", "--server.address", "0.0.0.0"]
```