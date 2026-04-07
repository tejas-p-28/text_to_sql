#!/usr/bin/env python3
"""
Database setup script for the Text-to-SQL application
"""

import os
import urllib.request
import zipfile
import shutil
from pathlib import Path

def download_chinook_database():
    """Download and extract the Chinook database"""
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)

    db_path = data_dir / "chinook.db"
    zip_path = data_dir / "chinook.zip"
    url = "https://www.sqlitetutorial.net/wp-content/uploads/2018/03/chinook.zip"

    # Check if database already exists
    if db_path.exists():
        print(f"Database already exists at {db_path}")
        return True

    try:
        print("Downloading Chinook database...")

        # Download the zip file
        with urllib.request.urlopen(url) as response:
            with open(zip_path, 'wb') as f:
                shutil.copyfileobj(response, f)

        print("Extracting database...")

        # Extract the database
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(data_dir)

        # Clean up zip file
        zip_path.unlink()

        print(f"Database extracted to {db_path}")
        return True

    except Exception as e:
        print(f"Error downloading database: {e}")
        return False

def verify_database():
    """Verify that the database exists and is accessible"""
    db_path = Path("data/chinook.db")

    if not db_path.exists():
        print(f"Database not found at {db_path}")
        return False

    try:
        import sqlite3
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()

        # Check if tables exist
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()

        if not tables:
            print("No tables found in database")
            return False

        print(f"Database verified. Found {len(tables)} tables:")
        for table in tables[:5]:  # Show first 5 tables
            print(f"  - {table[0]}")

        if len(tables) > 5:
            print(f"  ... and {len(tables) - 5} more")

        conn.close()
        return True

    except Exception as e:
        print(f"Error verifying database: {e}")
        return False

def main():
    """Main setup function"""
    print("Setting up Chinook database for Text-to-SQL application...")

    # Download database
    if not download_chinook_database():
        print("Failed to download database")
        return False

    # Verify database
    if not verify_database():
        print("Database verification failed")
        return False

    print("Database setup completed successfully!")
    return True

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)