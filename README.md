
# Personal Expense Tracker

## Project Overview

The Personal Expense Tracker is a Python-based console application
designed to help users manage personal finances by recording income,
tracking expenses, monitoring monthly budgets, and generating
financial reports.

The application uses SQLite for persistent data storage and Pandas
for financial analysis.

## Problem Statement

Managing personal finances manually can make it difficult to track
daily spending, understand financial habits, and maintain monthly
budgets.

This project provides a centralized solution for recording financial
transactions and monitoring spending patterns.

## Project Objectives

- Track daily income and expenses.
- Manage financial transactions using CRUD operations.
- Categorize transactions.
- Calculate income, expenses, and account balance.
- Monitor monthly spending limits.
- Generate monthly financial reports.
- Analyze category-wise expenses.
- Export transaction records to CSV.

## Features

1. Add Income
2. Add Expense
3. View All Transactions
4. Search Transactions
5. Update Transactions
6. Delete Transactions
7. Financial Summary
8. Monthly Reports
9. Category-wise Expense Analysis
10. Monthly Budget Management
11. CSV Export

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Database management |
| Pandas | Data analysis |
| Matplotlib | Data visualization dependency |
| Decimal | Financial calculations |
| unittest | Automated testing |

## Project Architecture

```text
Personal_Expense_Tracker/
|
|-- main.py
|-- config.py
|-- database.py
|
|-- models/
|   |-- transaction.py
|
|-- services/
|   |-- expense_service.py
|   |-- income_service.py
|   |-- report_service.py
|   |-- budget_service.py
|
|-- utils/
|   |-- validators.py
|   |-- helpers.py
|
|-- tests/
|   |-- test_project.py
|
|-- database/
|   |-- expense_tracker.db
|
|-- exports/
|
|-- sample_data.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## Database Design

### Transactions

Stores all income and expense records.

- transaction_id
- transaction_type
- amount
- category
- description
- transaction_date
- created_at

### Categories

Stores income and expense categories.

- category_id
- category_name
- category_type

### Budgets

Stores monthly category-wise spending limits.

- budget_id
- category
- monthly_limit
- month

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/alfahadk/Personal_Expense_Tracker.git
```

### 2. Navigate to the project

```bash
cd Personal_Expense_Tracker
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

The SQLite database and required tables are initialized
automatically when the application starts.

## Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Export Data

The application supports exporting transaction records
into CSV format.

Exported files are stored in the exports directory.

## Future Enhancements

- Interactive Streamlit dashboard.
- Income and expense visualization.
- Advanced financial forecasting.
- Recurring transaction management.
- User authentication.
- Database backup and recovery.
- Spending trend analysis.

## Author

Al Fahad K

GitHub: https://github.com/alfahadk

LinkedIn: https://www.linkedin.com/in/alfahadk/

## License

This project is available for educational and portfolio purposes.
