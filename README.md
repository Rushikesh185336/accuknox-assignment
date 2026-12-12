# AccuKnox Assignment 1

Three small Python scripts for fetching API data, plotting local JSON data, and importing a CSV into SQLite.

## Setup

```sh
pip install -r requirements.txt
```

## 1. Open Library Books (`books.py`)

Fetches 10 books for `"python programming"` from `https://openlibrary.org/search.json`, saves them to `books.db`, and prints them sorted by `year`.

```sh
python books.py
```

Notes:
- Missing authors default to `""` (not `NULL`) so `UNIQUE (title, author)` catches duplicates.
- Missing `first_publish_year` is stored as `NULL` so numeric sorting on `year` still works.
- Re-running the script ignores duplicate `(title, author)` rows via `INSERT OR IGNORE`.

Output:
```text
('Learning Python', 'Mark Lutz, David Ascher', 1999)
('Python programming', 'John M. Zelle', 2003)
('Core Python programming', 'Wesley Chun', 2006)
('Black Hat Python', 'Justin Seitz, Tim Arnold', 2014)
('Core Python Programming', 'R. Nageswara Rao', 2016)
('Python Programming', 'Adam Stewart', 2016)
('Python', 'Joshua Welsh', 2017)
('Python Programming', 'Reema Thareja', 2019)
('Python Programming', 'Sarah Stewart', 2019)
('Python Programming Crash Course', 'Alex Jaxson', 2022)
```

## 2. Student Scores (`scores.py`)

Fetches `scores.json` from a local HTTP server, calculates the average score, and saves a bar chart to `scores.png`.

Notes:
- `scores.json` uses 8 mock student entries served locally instead of an external API.

Terminal 1:
```sh
python -m http.server 8000
```

Terminal 2:
```sh
python scores.py
```

Output:
```text
Average score: 83.00
Saved chart to scores.png
```

## 3. CSV to SQLite (`import_users.py`)

Reads `users.csv` with `csv.DictReader`, skips rows with a blank name or invalid email, and inserts unique emails into `users.db`.

```sh
python import_users.py
```

Output (run twice):
```text
Skipping invalid row: name='Charlie Brown', email='charlie-invalid-email'
Skipping invalid row: name='', email='missingname@example.com'
Skipping invalid row: name='Eve Adams', email='eve@invalid'
Total saved users: 3
(1, 'Alice Johnson', 'alice@example.com')
(2, 'Bob Smith', 'bob@example.com')
(3, 'Dana Lee', 'dana@example.org')
```
