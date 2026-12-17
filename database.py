import sqlite3
from contextlib import contextmanager


@contextmanager
def database_connection(database_path):
    """Open a SQLite connection and always close it after the transaction."""
    conn = sqlite3.connect(database_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def init_database(database_path):
    """Create the book catalog and add catalog fields to an older database."""
    with database_connection(database_path) as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL COLLATE NOCASE UNIQUE
            )"""
        )
        conn.execute(
            """CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                quantity INTEGER NOT NULL DEFAULT 0,
                isbn TEXT,
                category_id INTEGER REFERENCES categories(id)
            )"""
        )

        columns = {
            row["name"] for row in conn.execute("PRAGMA table_info(books)")
        }
        if "quantity" not in columns:
            conn.execute(
                "ALTER TABLE books ADD COLUMN quantity INTEGER NOT NULL DEFAULT 0"
            )
            if "quality" in columns:
                conn.execute("UPDATE books SET quantity = quality")
        if "isbn" not in columns:
            conn.execute("ALTER TABLE books ADD COLUMN isbn TEXT")
        if "category_id" not in columns:
            conn.execute(
                "ALTER TABLE books ADD COLUMN category_id INTEGER "
                "REFERENCES categories(id)"
            )

        conn.execute(
            """CREATE UNIQUE INDEX IF NOT EXISTS idx_books_isbn_unique
               ON books(isbn) WHERE isbn IS NOT NULL AND isbn != ''"""
        )
