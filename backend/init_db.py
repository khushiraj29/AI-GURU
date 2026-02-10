"""Initialize the SQLite database for AI GURU.

Run this script to create the database file and tables explicitly.
The `DatabaseManager` will auto-create tables on first import, so this
is optional but useful for manual initialization or CI steps.
"""
from dotenv import load_dotenv
import os

def main():
    load_dotenv()
    db_path = os.getenv('DATABASE_PATH', 'database/ai_guru.db')

    # Import here so it uses the correct relative path
    from database_manager import DatabaseManager

    dm = DatabaseManager(db_path=db_path)
    print(f"Database initialized at: {db_path}")


if __name__ == '__main__':
    main()
