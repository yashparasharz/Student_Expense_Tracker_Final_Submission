# Student Expense Tracker — Python Project

**Course:** Computational Thinking and Programming (2026CSAE100)  
**Final evaluation deadline:** 30 November 2026  
**Project:** Student Expense Tracker: A Python-Based Expense Management System

## Team
| Member | Enrollment number |
|---|---|
| Sampurna Kumar | S26CSEU0360 |
| Krishna Rajdeep | S26CSEU0370 |
| Suryansh Raghuvanshi | S26CSEU0366 |
| Yash Parashar | S26CSEU0358 |

## Features
- Add expenses with date, amount, category and description
- View all saved expenses
- Search by category or description
- Calculate total, category-wise and month-wise expenditure
- Delete a record by ID
- Export a readable text report
- Store records persistently in CSV
- Validate dates, amounts and required text fields

## Requirements
- Python 3.8 or later
- No third-party packages required (standard library only)

## Run
Open a terminal in this folder and execute:

```bash
python expense_tracker.py
```

The program creates/uses `expenses.csv` beside the Python file. A sample dataset is provided in `data/sample_expenses.csv`. To start with a clean file, rename or delete `expenses.csv` before running.

## Test
```bash
python -m unittest -v
```

## Project files
- `expense_tracker.py` — main application
- `test_expense_tracker.py` — basic automated tests
- `expenses.csv` — sample starting data (copy or clear before demo)
- `data/sample_expenses.csv` — backup sample dataset
- `flowchart.mmd` — Mermaid flowchart source
- `Project_Report.docx` and `Project_Report.pdf` — documentation
- `Project_Presentation.pptx` — presentation
- `Viva_Questions.md` — viva preparation
- `sample_output.txt` — sample console interaction

