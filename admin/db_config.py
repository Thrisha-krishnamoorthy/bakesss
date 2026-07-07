import sqlite3
import os

# SQLite database configuration
DB_PATH = os.path.join(os.path.dirname(__file__), 'bakes_db.sqlite')

def get_db_connection():
    """Get SQLite database connection"""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row  # This enables column access by name
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to SQLite: {e}")
        return None 