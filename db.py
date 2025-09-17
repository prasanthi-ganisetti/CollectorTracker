import sqlite3

def connect():
    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            director TEXT,
            genre TEXT,
            year INTEGER,
            rating REAL,
            hero TEXT
        )
    """)
    conn.commit()
    conn.close()
