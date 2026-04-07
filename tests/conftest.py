"""
Pytest configuration and fixtures
"""

import pytest
import os
import sys
from pathlib import Path

# Add the app directory to Python path
app_path = Path(__file__).parent.parent / "app"
sys.path.insert(0, str(app_path))

@pytest.fixture
def sample_dataframe():
    """Sample DataFrame for testing"""
    import pandas as pd
    return pd.DataFrame({
        'name': ['Alice', 'Bob', 'Charlie'],
        'age': [25, 30, 35],
        'city': ['New York', 'London', 'Paris']
    })

@pytest.fixture
def mock_config():
    """Mock configuration for testing"""
    return {
        "openai_api_key": "test_key",
        "database_path": "data/test.db",
        "debug": True,
        "max_tokens": 1000,
        "model_name": "gpt-3.5-turbo",
    }

@pytest.fixture
def test_db_path(tmp_path):
    """Temporary database path for testing"""
    return str(tmp_path / "test.db")