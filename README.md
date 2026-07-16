# PR Logger

A simple command-line Personal Record (PR) tracker built with **Python** and **SQLite**.

## Features

* Add a new PR
* View all PRs
* Edit an existing PR
* Delete a PR
* Search PRs by exercise
* Input validation for weight, repetitions, and date

## Technologies

* Python 3
* SQLite
* Object-Oriented Programming (OOP)

## Project Structure

```text
.
├── main.py          # Main menu and program loop
├── pr_logger.py     # Application logic
├── database.py      # SQLite database operations
└── prlogger.db      # SQLite database (created automatically)
```

## How to Run

1. Clone the repository.

```bash
git clone <repository-url>
```

2. Navigate to the project folder.

```bash
cd pr-logger
```

3. Run the application.

```bash
python main.py
```

## What I Practiced

* Object-Oriented Programming
* Working with SQLite databases
* CRUD operations (Create, Read, Update, Delete)
* SQL queries (`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `WHERE`, `LIKE`, `ORDER BY`)
* Input validation
* Organizing a Python project into multiple modules

## Future Improvements

* Store dates using SQLite's date format.
* Export PR history to CSV.
* Add statistics (best PR per exercise, total lifts, etc.).
* Improve terminal formatting.
* Add unit tests.

## License

This project is for learning and educational purposes.
