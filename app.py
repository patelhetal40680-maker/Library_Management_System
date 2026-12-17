import os
import sqlite3
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

from database import database_connection, init_database


app = Flask(__name__)
app.config["DATABASE"] = str(Path(__file__).with_name("library.db"))
init_database(app.config["DATABASE"])


@app.route("/")
def home():
    with database_connection(app.config["DATABASE"]) as conn:
        stats = conn.execute(
            """SELECT COUNT(*) AS titles,
                      COALESCE(SUM(quantity), 0) AS copies,
                      COUNT(DISTINCT category_id) AS categories
               FROM books"""
        ).fetchone()
    return render_template("index.html", stats=stats)


@app.route("/add", methods=["GET", "POST"])
def add_book():
    error = None

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        isbn = request.form.get("isbn", "").strip() or None
        category = request.form.get("category", "").strip() or "Uncategorized"
        quantity_text = request.form.get("quantity", "").strip()

        if not title or not author:
            error = "Enter both a book title and an author."
        elif len(title) > 150 or len(author) > 150:
            error = "Title and author must be 150 characters or fewer."
        elif isbn and len(isbn) > 32:
            error = "ISBN must be 32 characters or fewer."
        elif len(category) > 80:
            error = "Category must be 80 characters or fewer."
        elif not quantity_text.isdecimal():
            error = "Quantity must be a whole number greater than or equal to zero."
        else:
            try:
                quantity = int(quantity_text)
                with database_connection(app.config["DATABASE"]) as conn:
                    conn.execute(
                        "INSERT OR IGNORE INTO categories(name) VALUES (?)",
                        (category,),
                    )
                    category_id = conn.execute(
                        "SELECT id FROM categories WHERE name = ? COLLATE NOCASE",
                        (category,),
                    ).fetchone()["id"]
                    conn.execute(
                        """INSERT INTO books(title, author, isbn, category_id, quantity)
                           VALUES (?, ?, ?, ?, ?)""",
                        (title, author, isbn, category_id, quantity),
                    )
            except sqlite3.IntegrityError:
                error = "That ISBN is already in the library. Enter a unique ISBN."
            except ValueError:
                error = "Enter a valid whole-number quantity."
            else:
                return redirect(url_for("view_books"))

    with database_connection(app.config["DATABASE"]) as conn:
        categories = conn.execute(
            "SELECT name FROM categories ORDER BY name COLLATE NOCASE"
        ).fetchall()
    return render_template("add_book.html", categories=categories, error=error), (
        400 if error else 200
    )


@app.route("/books")
def view_books():
    search = request.args.get("q", "").strip()
    availability = request.args.get("availability", "").strip()

    conditions = []
    parameters = []
    if search:
        escaped = search.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        pattern = "%" + escaped + "%"
        conditions.append(
            "(b.title LIKE ? ESCAPE '\\' OR b.author LIKE ? ESCAPE '\\' "
            "OR b.isbn LIKE ? ESCAPE '\\')"
        )
        parameters.extend([pattern, pattern, pattern])
    if availability == "available":
        conditions.append("b.quantity > 0")
    elif availability == "out":
        conditions.append("b.quantity = 0")

    query = """SELECT b.id, b.title, b.author, b.isbn, b.quantity,
                      c.name AS category
               FROM books AS b
               LEFT JOIN categories AS c ON c.id = b.category_id"""
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    query += " ORDER BY b.title COLLATE NOCASE, b.id"

    with database_connection(app.config["DATABASE"]) as conn:
        books = conn.execute(query, parameters).fetchall()
    return render_template(
        "view_books.html",
        books=books,
        search=search,
        availability=availability,
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.environ.get("PORT", "5051")),
        debug=os.environ.get("FLASK_DEBUG") == "1",
    )
