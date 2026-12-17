# Library Management System

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Database](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?logo=bootstrap&logoColor=white)](https://getbootstrap.com/)

A beginner-friendly web application for organizing a library book catalog. This project currently provides a dashboard and book catalog workflows. Student management, lending, returns, and other features are listed as planned rather than represented as implemented.

## Project Overview

The Library Management System is a Flask web application that stores book records in a local SQLite database. Library staff can add books, browse the catalog, search by title, author, or ISBN, and see whether copies are in stock.

The current version is a foundation for a larger library application. It demonstrates how Python, Flask, Jinja templates, HTML, CSS, Bootstrap, and SQL work together in a small project. The database is initialized automatically when the application starts.

## Features

### Implemented

- Add a book with its title, author, quantity, optional ISBN, and category.
- Reject invalid form values and prevent duplicate ISBN values.
- View the book catalog, including category, copy count, and stock status.
- Search the catalog by title, author, or ISBN.
- Filter books by available or out-of-stock status.
- View a dashboard with counts for book titles, total copies, and categories.
- Preserve and update supported older SQLite book schemas during database initialization.
- Responsive page layout using Bootstrap 5 and project CSS.

### Planned

- Edit book details and delete books.
- Student registration and student records.
- Book issuing, returns, due dates, and issue history.
- Availability tracking based on active loans.
- Overdue detection and fine calculation.
- Admin login and role-based access.
- Book-cover uploads, reports, and data exports.
- Dashboard statistics for students, loans, and overdue books.

> **Current availability meaning:** The catalog labels books with a quantity greater than zero as “Available” and quantity zero as “Out of stock.” It does not yet track individual issued copies.

## Technologies Used

| Technology | Purpose in this project |
|---|---|
| Python 3 | Application logic, validation, and database operations. |
| Flask | URL routes, request handling, and rendering HTML templates. |
| SQLite | Stores book and category records in `library.db`. |
| HTML5 | Defines the structure and forms of the application pages. |
| CSS3 | Provides the custom responsive layout and visual styling. |
| Bootstrap 5 | Supplies layout and interface components; CSS and JavaScript bundle are loaded from a CDN. |
| Jinja2 | Renders Flask templates and displays database records. |
| JavaScript | The Bootstrap JavaScript bundle is included. This project currently has no custom JavaScript file. |

## Project Folder Structure

```text
Library_management_system/
├── app.py
├── database.py
├── library.db
├── requirements.txt
├── README.md
├── static/
│   └── style.css
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── add_book.html
│   └── view_books.html
├── tests/
│   └── test_books.py
└── .vscode/
    ├── c_cpp_properties.json
    ├── launch.json
    └── settings.json
```

`library.db` is the local application database. Python bytecode folders such as `__pycache__` are generated automatically and are not part of the application source.

## Installation Requirements

- **Python 3.9 or newer.** Flask 3 requires a supported Python 3 version.
- **Visual Studio Code** (recommended for editing and running the project).
- **Git** (optional; needed only to clone the project).
- An internet connection when loading Bootstrap 5 from its CDN.

Check that Python is installed. In PowerShell or Command Prompt, run:

```powershell
python --version
```

If `python` is not recognized, try the Windows Python launcher:

```powershell
py --version
```

The Python package used by the app is Flask. SQLite support is included with Python's standard library; it does not need a separate pip package.

## Download or Clone the Project

### Clone with Git

Replace `YOUR_USERNAME` and `YOUR_REPOSITORY` with the actual GitHub account and repository names:

```powershell
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### Download as a ZIP

1. Open the project repository page on GitHub.
2. Select **Code**, then **Download ZIP**.
3. Extract the ZIP file.
4. Open the extracted `Library_management_system` folder in Visual Studio Code.

## Run the Project on Windows

The application binds to `127.0.0.1` and uses port **5051** by default. This is the project's configured port; it is not Flask's usual port 5000.

### Step 1: Open the project folder

In Visual Studio Code, select **File > Open Folder...** and choose the project folder.

### Step 2: Open the VS Code terminal

Select **Terminal > New Terminal**. Confirm that the terminal is in the project root (the folder containing `app.py`).

If needed, change to the project folder:

```powershell
cd "C:\path\to\Library_management_system"
```

Replace the example path with the folder where you cloned or extracted the project.

### Step 3: Create a virtual environment

```powershell
python -m venv venv
```

### Step 4: Activate the virtual environment

In PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

In Command Prompt:

```bat
venv\Scripts\activate.bat
```

When activation succeeds, the terminal prompt usually shows `(venv)`.

### Step 5: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 6: Run the Flask application

```powershell
python app.py
```

### Step 7: Open the application

Visit [http://127.0.0.1:5051/](http://127.0.0.1:5051/) in your browser.

The other implemented pages are:

- Add a book: [http://127.0.0.1:5051/add](http://127.0.0.1:5051/add)
- Book catalog: [http://127.0.0.1:5051/books](http://127.0.0.1:5051/books)

To stop the development server, focus the terminal where it is running and press **CTRL + C**.

### Use a different port

Set the `PORT` environment variable before starting the application.

PowerShell:

```powershell
$env:PORT = "5052"
python app.py
```

Command Prompt:

```bat
set PORT=5052
python app.py
```

Then open `http://127.0.0.1:5052/`.

## Database Information

The application stores its data in `library.db` in the project root. On startup, `database.py` creates the required tables and adds supported catalog columns to an older `books` table when needed.

### Current tables

| Table | Columns and relationships |
|---|---|
| `books` | `id` (primary key), `title`, `author`, `quantity`, optional `isbn`, and `category_id`. |
| `categories` | `id` (primary key) and unique `name`. |

`books.category_id` references `categories.id`. Each database connection enables SQLite foreign-key enforcement. A unique index prevents duplicate non-empty ISBN values; ISBN is optional.

The database currently covers the book catalog only. Student and loan/issue tables have not been implemented.

### Back up your records

Stop the application and copy `library.db` to a safe location before making manual database changes. Do not delete the database to troubleshoot an error unless you have backed up any records you need.

## Application Usage

### Add a book

1. Open **Add a Book** from the sidebar or visit `/add`.
2. Enter a title and author.
3. Optionally enter an ISBN and category.
4. Enter the number of copies. Use `0` for an out-of-stock title.
5. Select **Save book**. A successful save returns you to the catalog.

### View and search the catalog

1. Open **Book Catalog** or visit `/books`.
2. Search by book title, author, or ISBN.
3. Optionally select **Available** or **Out of stock** to filter by quantity.
4. Select **Search** to apply the search and filter.
5. Select **Clear** to remove active filters.

### Dashboard

The dashboard (`/`) currently displays the number of book titles, total copies, and categories present in the catalog.

### Not available yet

Editing and deleting books, managing students, issuing and returning books, and calculating fines are planned features. They do not have working screens or routes in the current version.

## Screenshots

Add screenshots to this section as the project grows. The student and issue/return pages are planned and do not exist yet.

| Page | Screenshot |
|---|---|
| Dashboard | *Screenshot placeholder — add a dashboard image here.* |
| Add Book Page | *Screenshot placeholder — add an Add Book image here.* |
| View Books Page | *Screenshot placeholder — add a catalog image here.* |
| Student Management Page | *Planned — page not implemented.* |
| Issue and Return Page | *Planned — page not implemented.* |

## Common Errors and Solutions

### `python` is not recognized

Try the Python launcher:

```powershell
py --version
py -m venv venv
```

If that also fails, install Python from [python.org](https://www.python.org/downloads/windows/) and enable the option to add Python to `PATH` during installation. Reopen the terminal after installation.

### `ModuleNotFoundError: No module named 'flask'`

Activate the virtual environment, then install the project requirements:

```powershell
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### A dependency is missing

Confirm that the VS Code terminal is in the project root and install dependencies with:

```powershell
python -m pip install -r requirements.txt
```

### Port already in use

Choose another port. In PowerShell:

```powershell
$env:PORT = "5052"
python app.py
```

Open `http://127.0.0.1:5052/`. If you control the other server, you can stop it with **CTRL + C** in its terminal.

### `TemplateNotFound`

Run the app from the project root and confirm the templates are in the `templates` folder:

```text
Library_management_system/
├── app.py
└── templates/
    ├── base.html
    ├── index.html
    ├── add_book.html
    └── view_books.html
```

Check the spelling and capitalization of the requested template filename.

### Database errors

- Make sure the project folder is writable and `library.db` is not open in another database tool with a write lock.
- Stop and restart the Flask application so database initialization can run.
- Back up `library.db` before any manual repair or schema change.
- Do not delete `library.db` if it contains records you need.

### PowerShell blocks virtual-environment activation

For a temporary permission change in the current PowerShell window only, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\venv\Scripts\Activate.ps1
```

Alternatively, activate the environment from Command Prompt:

```bat
venv\Scripts\activate.bat
```

## Future Enhancements

Planned improvements include:

- Book edit and delete workflows.
- Student records and student ID generation.
- Book issue and return workflows with due dates and history.
- Availability based on copies currently on loan.
- Overdue tracking and configurable fine calculation.
- Admin authentication and authorization.
- Book cover uploads, reports, CSV export, and additional dashboard statistics.
- Automated database backups and security improvements such as CSRF protection.

## Learning Outcomes

This project demonstrates:

- **Python:** functions, input handling, validation, modules, and exception handling.
- **Flask:** URL routes, HTTP methods, request forms, redirects, and template rendering.
- **SQL and SQLite:** relational tables, primary/foreign keys, unique indexes, parameterized queries, and persistent storage.
- **HTML5 and Jinja2:** reusable templates, forms, and rendering database records.
- **CSS3 and Bootstrap:** responsive page structure and interface styling.
- **CRUD concepts:** create and read operations are implemented for the book catalog; update and delete operations are planned.
- **Testing:** automated tests for adding/searching books, validation, duplicate ISBNs, stock filtering, and legacy database migration.

## Author and License

- **Author:** `[Your Name]`
- **GitHub:** `[Your GitHub Profile URL]`
- **License:** `[Choose and add a license before publishing]`

No license is currently specified. Add a `LICENSE` file with the license you choose before redistributing this project.
#   L i b r a r y _ M a n a g e m e n t _ S y s t e m  
 #   L i b r a r y _ M a n a g e m e n t _ S y s t e m  
 