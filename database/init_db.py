
from pathlib import Path
from db_connection import get_connection

# Locate schema.sql
BASE_DIR = Path(__file__).resolve().parent
SCHEMA_PATH = BASE_DIR / "schema.sql"


def initialize_database():

    # Read SQL file
    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        sql_script = file.read()

    # Connect to database
    conn = get_connection()

    # Execute SQL commands
    conn.executescript(sql_script)

    conn.commit()
    conn.close()

    print("Database tables created successfully!")


if __name__ == "__main__":
    initialize_database()
