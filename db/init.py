"""Initialize and manage the SQLite database."""
import sqlite3
import os
from config import DB_PATH

def init_database():
    """Create database and schema if they don't exist."""
    # Ensure data directory exists
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Read and execute schema
    schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_path, "r") as f:
        cursor.executescript(f.read())

    conn.commit()
    conn.close()
    print(f"OK Database initialized at {DB_PATH}")

if __name__ == "__main__":
    init_database()
