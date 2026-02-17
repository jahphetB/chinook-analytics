import sqlite3

# Create and returns a SQLite connection to the chinook database
def get_connection(db_path="Chinook.db"):
    return sqlite3.connect(db_path)

# Create a database connection and returns a cursor.
def get_cursor(db_path="Chinook.db"):
    conn = get_connection(db_path)
    return conn.cursor()