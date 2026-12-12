# AccuKnox Assignment 1

Python scripts covering REST API ingestion, local data visualization, and CSV-to-SQLite ETL with deduplication.

## Setup

Install dependencies from `requirements.txt`:

```sh
pip install -r requirements.txt
```

---

## Task 1: Open Library Books (`books.py`)

Fetches book records from `https://openlibrary.org/search.json` (`q="python programming"`, `limit=10`), handles request errors, stores them in SQLite (`books.db`), and prints the rows ordered by `year`.

### Run
```sh
python books.py
```

### Assumptions
- Missing `title` defaults to `"Unknown"`.
- Missing `author_name` defaults to `""` (empty string) instead of `NULL` so SQLite's `UNIQUE (title, author)` constraint prevents duplicate rows even when author data is absent.
- Missing `first_publish_year` is stored as `None` (`NULL` in SQLite) so numeric sorting and filtering on `year` remain accurate.
- Duplicate `(title, author)` pairs are ignored via `INSERT OR IGNORE`.

### Example Output
Prints 10 `(title, author, year)` tuples ordered by publication year, e.g.:
```text
('Core Python Programming', 'Wesley J. Chun', 2016)
...
```

---

## Task 2: Student Scores (`scores.py`)

Fetches student score records from a local HTTP server serving `scores.json`, calculates the average score, and saves a bar chart (`scores.png`) with a dashed horizontal average line.

### Run
1. In **Terminal 1**, start a local HTTP server in the project folder:
   ```sh
   python -m http.server 8000
   ```
2. In **Terminal 2**, run the script:
   ```sh
   python scores.py
   ```

### Assumptions
- **Mock data:** `scores.json` contains 8 invented student records (`name` and `score`) served locally over `http://localhost:8000/scores.json` rather than an external live API.
- Uses the non-interactive Matplotlib `Agg` backend so `scores.png` is generated cleanly without requiring a GUI window.

### Expected Output
```text
Average score: 83.00
Saved chart to scores.png
```

---

## Task 3: CSV to SQLite Import (`import_users.py`)

Reads `users.csv` using `csv.DictReader`, skips rows with blank names or invalid email addresses, and inserts valid unique users into `users.db` using `UNIQUE` on `email` and `INSERT OR IGNORE`.

### Run
```sh
python import_users.py
```

### Assumptions
- Email validation checks a basic `local@domain.tld` pattern (`^[^@\s]+@[^@\s]+\.[^@\s]+$`), trims whitespace, and lowercases emails for consistent deduplication.
- Rows with a blank `name` or invalid `email` are logged and skipped before database insertion.
- Re-running the script with the same CSV keeps the user count unchanged because duplicate emails are ignored.

### Sample Output
```text
Skipping invalid row: name='Charlie Brown', email='charlie-invalid-email'
Skipping invalid row: name='', email='missingname@example.com'
Skipping invalid row: name='Eve Adams', email='eve@invalid'
Total saved users: 3
(1, 'Alice Johnson', 'alice@example.com')
(2, 'Bob Smith', 'bob@example.com')
(3, 'Dana Lee', 'dana@example.org')
```
