#!/usr/bin/env python3
"""
Database exploration script to show what's in the Chinook database
"""

import sqlite3
import pandas as pd
from pathlib import Path

def explore_database():
    """Explore and display database contents"""
    db_path = Path("data/chinook.db")

    if not db_path.exists():
        print("❌ Database not found at data/chinook.db")
        return

    print("🔍 Exploring Chinook Database")
    print("=" * 50)

    try:
        conn = sqlite3.connect(str(db_path))

        # Get all tables
        tables_df = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table'", conn)
        tables = tables_df['name'].tolist()

        print(f"📊 Found {len(tables)} tables:")
        print("-" * 30)

        for i, table in enumerate(tables, 1):
            print(f"{i}. {table}")

        print("\n" + "=" * 50)

        # Show details for each table
        for table in tables:
            print(f"\n📋 Table: {table}")
            print("-" * 20)

            # Get table info
            try:
                # Get column information
                columns_df = pd.read_sql_query(f"PRAGMA table_info({table})", conn)
                print(f"Columns ({len(columns_df)}):")
                for _, row in columns_df.iterrows():
                    nullable = "NULL" if row['notnull'] == 0 else "NOT NULL"
                    print(f"  - {row['name']} ({row['type']}) {nullable}")

                # Get row count
                count_df = pd.read_sql_query(f"SELECT COUNT(*) as count FROM {table}", conn)
                row_count = count_df.iloc[0]['count']
                print(f"Rows: {row_count}")

                # Show sample data (first 3 rows)
                if row_count > 0:
                    sample_df = pd.read_sql_query(f"SELECT * FROM {table} LIMIT 3", conn)
                    print(f"\nSample data (first 3 rows):")
                    print(sample_df.to_string(index=False))

            except Exception as e:
                print(f"Error reading table {table}: {e}")

            print()

        conn.close()
        print("✅ Database exploration complete!")

    except Exception as e:
        print(f"❌ Error exploring database: {e}")

if __name__ == "__main__":
    explore_database()