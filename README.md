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

## Important before submission
1. Run the program on the computer that will be used for demonstration.
2. Run the automated tests and record the actual result.
3. Capture genuine screenshots of the running program and insert them into the report if your faculty requires screenshots.
4. Confirm the prescribed LMS report format, section/batch, faculty name and any cover-page requirements. These were not included in the notice shared here.
5. Replace suggested team responsibilities with each member's actual contribution.
6. Upload the project folder to a GitHub repository and verify that it is public/accessibly shared. Add the repository URL to your submission.
7. Add your actual LinkedIn profile URL where required.

## Scope and limitations
This is a beginner-level, local, single-user command-line application. It does not integrate with bank accounts, perform online payments, provide cloud synchronization or implement user authentication.
