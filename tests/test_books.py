import os
import sqlite3
import tempfile
import unittest
from contextlib import closing

from app import app
from database import init_database


class BookCatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = os.path.join(self.temp_dir.name, "test_library.db")
        app.config["DATABASE"] = self.database_path
        init_database(self.database_path)
        self.client = app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_find_book(self):
        response = self.client.post(
            "/add",
            data={
                "title": "The Alchemist",
                "author": "Paulo Coelho",
                "isbn": "9780061122415",
                "category": "Fiction",
                "quantity": "2",
            },
        )
        self.assertEqual(response.status_code, 302)
        response = self.client.get("/books?q=9780061122415&availability=available")
        self.assertContains(response, "The Alchemist")
        self.assertContains(response, "Fiction")

    def test_rejects_duplicate_isbn(self):
        form = {
            "title": "First title",
            "author": "First author",
            "isbn": "same-isbn",
            "category": "History",
            "quantity": "1",
        }
        self.client.post("/add", data=form)
        form["title"] = "Second title"
        response = self.client.post("/add", data=form)
        self.assertEqual(response.status_code, 400)
        self.assertContains(response, "ISBN is already", status_code=400)

    def test_validates_quantity_and_required_fields(self):
        response = self.client.post(
            "/add",
            data={"title": "Book", "author": "Author", "quantity": "-1"},
        )
        self.assertEqual(response.status_code, 400)
        self.assertContains(response, "whole number", status_code=400)
        with closing(sqlite3.connect(self.database_path)) as conn:
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM books").fetchone()[0], 0)

    def test_filters_out_of_stock_books(self):
        self.client.post(
            "/add",
            data={
                "title": "Unavailable title",
                "author": "Author",
                "quantity": "0",
            },
        )
        response = self.client.get("/books?availability=out")
        self.assertContains(response, "Unavailable title")
        self.assertContains(response, "Out of stock")

    def test_migrates_legacy_quantity_typo(self):
        legacy_path = os.path.join(self.temp_dir.name, "legacy.db")
        with closing(sqlite3.connect(legacy_path)) as conn:
            with conn:
                conn.execute(
                    """CREATE TABLE books (
                        id INTEGER PRIMARY KEY,
                        title TEXT,
                        author TEXT,
                        quality INTEGER
                    )"""
                )
                conn.execute(
                    "INSERT INTO books(title, author, quality) VALUES (?, ?, ?)",
                    ("Legacy title", "Legacy author", 4),
                )
        init_database(legacy_path)
        with closing(sqlite3.connect(legacy_path)) as conn:
            self.assertEqual(
                conn.execute("SELECT quantity FROM books").fetchone()[0],
                4,
            )

    def assertContains(self, response, text, status_code=200):
        self.assertEqual(response.status_code, status_code)
        self.assertIn(text.encode(), response.data)


if __name__ == "__main__":
    unittest.main()
