
import sqlite3
from pathlib import Path

# Get the database folder location
BASE_DIR = Path(__file__).resolve().parent

# Database file path
DATABASE_PATH = BASE_DIR / "church.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)

    # Enable foreign key relationships
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


if __name__ == "__main__":
    conn = get_connection()

    print("Database connected successfully!")

    conn.close()
