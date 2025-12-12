import sqlite3

DB_NAME = "expenses.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def initialize_db():
    conn = get_connection()
    with open("database/schema.sql", "r") as f:
        conn.executescript(f.read())
    conn.close()
