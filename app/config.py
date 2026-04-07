"""
Configuration management for the Text-to-SQL application
"""

import os
from dotenv import load_dotenv

def load_config():
    """Load configuration from environment variables"""
    load_dotenv()

    config = {
        "openai_api_key": os.getenv("OPENAI_API_KEY"),
        "database_path": os.getenv("DATABASE_PATH", "data/chinook.db"),
        "debug": os.getenv("DEBUG", "False").lower() == "true",
        "max_tokens": int(os.getenv("MAX_TOKENS", "1000")),
        "model_name": os.getenv("MODEL_NAME", "gpt-3.5-turbo"),
    }

    # Validate required configuration
    if not config["openai_api_key"]:
        raise ValueError("OPENAI_API_KEY environment variable is required")

    return config