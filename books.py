import sqlite3
import requests


def fetch_books(query="python programming", limit=10):
    """Fetch book records from the Open Library Search API."""
    url = "https://openlibrary.org/search.json"
    params = {
        "q": query,
        "limit": limit,
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as exc:
        print(f"Error fetching books from Open Library API: {exc}")
        return []

    books = []
    for book in data.get("docs", []):
        title = book.get("title", "Unknown")
        authors = ", ".join(book.get("author_name", []) or [])
        year = book.get("first_publish_year")
        books.append((title, authors, year))
    return books


def save_books(books, db_path="books.db"):
    """Create the books table if needed and insert unique books into SQLite."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                author TEXT,
                year INTEGER,
                UNIQUE (title, author)
            )
        """)
        cursor.executemany(
            "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
            books,
        )
        conn.commit()
    finally:
        conn.close()


def show_books(db_path="books.db"):
    """Read and print stored books ordered by publication year."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        rows = cursor.execute(
            "SELECT title, author, year FROM books ORDER BY year"
        ).fetchall()
        for row in rows:
            print(row)
    finally:
        conn.close()


if __name__ == "__main__":
    fetched_books = fetch_books()
    save_books(fetched_books)
    show_books()
