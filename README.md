# ExpenseTrack 💸

A modular command-line expense tracker built with Python to practice software engineering fundamentals, file persistence, and clean code organization.

## Features

- Add expenses with amount, category, description, and date.
- View saved expenses in an indexed, column-aligned CLI table.
- Edit and delete existing expenses by index.
- Validate user input (positive amounts, non-empty text, and `YYYY-MM-DD` dates).
- Persist expenses to `expenses.csv` using Python's `csv` module (`DictReader` / `DictWriter`) and reload them on startup.

## Project Structure

- `main.py` — Application entry point and CLI menu loop.
- `storage.py` — Expense CRUD operations (add, view, edit, delete) and CSV persistence.
- `utils.py` — Input validation helpers (`get_amount`, `get_text`, `get_date`).
- `analysis.py` — Spending metrics and data analysis (in progress).
- `expenses.csv` — Persistent CSV storage file generated at runtime.

## Built With

- Python (Standard Library: `csv`, `datetime`)
- Git and GitHub

## How to Run

1. Clone this repository:

   ```bash
   git clone [https://github.com/muhammaduqail007/expense-tracker.git](https://github.com/muhammaduqail007/expense-tracker.git)
   ```

2. Open the project folder:

   ```bash
   cd expense-tracker
   ```

3. Run the program:

   ```bash
   python main.py
   ```

## What I'm Learning

I'm using this project to practice modular Python architecture, CRUD operations on lists of dictionaries, input validation, CSV file handling, and Git feature-branch workflows.

## Future Improvements

- Search and filter expenses by category or date.
- Calculate spending metrics (total spend, true daily average, and category breakdowns) using `pandas`.
- Create spending visualizations using `Matplotlib`.

**Status:** In progress 🚧