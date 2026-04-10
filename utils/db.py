"""
db.py - Database connection and table initialization
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "employees.db")


def get_connection():
    """Returns a connection to the SQLite database."""
    return sqlite3.connect(DB_PATH)


def initialize_db():
    """Creates the employees table if it does not already exist."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT    NOT NULL,
            department  TEXT    NOT NULL,
            designation TEXT    NOT NULL,
            salary      REAL    NOT NULL,
            email       TEXT    UNIQUE NOT NULL,
            phone       TEXT,
            joining_date TEXT
        )
    """)

    conn.commit()
    conn.close()
