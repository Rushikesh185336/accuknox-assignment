import csv
import re
import sqlite3

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def is_valid_email(email):
    """Return True if the email matches a basic local@domain.tld format."""
    return bool(EMAIL_PATTERN.match(email))


def load_valid_users(csv_path="users.csv"):
    """Read users from a CSV file and skip rows with blank names or invalid emails."""
    valid_users = []
    with open(csv_path, mode="r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()
            if not name or not is_valid_email(email):
                print(f"Skipping invalid row: name={name!r}, email={email!r}")
                continue
            valid_users.append((name, email))
    return valid_users


def save_users(users, db_path="users.db"):
    """Create the users table if needed and insert unique users into SQLite."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)
        cursor.executemany(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            users,
        )
        conn.commit()
    finally:
        conn.close()


def show_users(db_path="users.db"):
    """Select and print all saved users from SQLite."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        rows = cursor.execute(
            "SELECT id, name, email FROM users ORDER BY id"
        ).fetchall()
        print(f"Total saved users: {len(rows)}")
        for row in rows:
            print(row)
    finally:
        conn.close()


if __name__ == "__main__":
    parsed_users = load_valid_users()
    save_users(parsed_users)
    show_users()

