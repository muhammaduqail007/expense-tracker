# ExpenseTrack 💸

A modular command-line expense and income tracker built with Python to practice software engineering fundamentals, defensive file persistence, and clean code organization.

## Features

- **Transaction Types:** Record both `income` and `expense` entries with case-insensitive input validation, stored normalized in lowercase.
- **Full CRUD Management:** Add entries (with batch entry), view them in an indexed, column-aligned CLI table, edit by index, and delete by index (with `'r'` to cancel).
- **Financial Summary & Sorting:** View total income, total expenses, and net balance (formatted to 2 decimal places) via a submenu, and sort transactions by amount (ascending/descending) without altering the saved order.
- **Input Validation:** Enforces finite positive amounts (`>= 0.01`, rounded to 2 decimals), non-empty text, valid `YYYY-MM-DD` dates (or press Enter for today's date), and valid transaction types (`income` or `expense`).
- **Defensive CSV Persistence:** Reads and writes `expenses.csv` in UTF-8 using Python's `csv` module (`DictReader` / `DictWriter`), validates headers against the expected 5 columns, trims whitespace and normalizes `'Type'` to lowercase on load, skips malformed rows, and warns on invalid data or headers.

## Project Structure

- `main.py` — Application entry point, CLI menu loop, and totals submenu.
- `storage.py` — CRUD operations, CLI table display, and validated CSV persistence (`DictReader` / `DictWriter`).
- `utils.py` — Input validation helpers (`get_amount`, `get_text`, `get_date`, `get_type`).
- `analysis.py` — Financial totals (`total_amount`) using `pandas` and non-destructive sorting (`sort_expenses`).
- `requirements.txt` — Direct third-party dependencies (`pandas`).

## Built With

- Python 3 (Standard Library: `csv`, `datetime`, `math`)
- `pandas` (see `requirements.txt`)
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
3. Create and activate a virtual environment, then install dependencies:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
4. Run the program:
   ```bash
   python main.py
   ```

## What I'm Learning

I'm using this project to practice modular Python design, CRUD operations on lists of dictionaries, defensive input and CSV validation, basic financial analysis with `pandas`, and Git feature-branch workflows.

## Future Improvements

- True daily spending averages and category breakdowns using `pandas`.
- Spending charts and visualizations using Matplotlib.
- Search and filter by category, date, or transaction type.
- Display truncation for very long descriptions.

**Status:** In progress 🚧