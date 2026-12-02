
import os
import sys
from datetime import date

PROJECT_PATH = os.path.dirname(os.path.abspath(__file__))

if PROJECT_PATH not in sys.path:
    sys.path.insert(0, PROJECT_PATH)

from database import initialize_database, get_connection
from services.expense_service import add_expense
from services.income_service import add_income
from services.budget_service import set_budget


def generate_sample_data():

    initialize_database()

    today = date.today()
    month = today.strftime("%Y-%m")
    transaction_date = today.strftime("%Y-%m-%d")

    samples = [
        ("income", "25000", "Salary", "Monthly salary"),
        ("income", "5000", "Freelancing", "Freelance project"),
        ("expense", "2500", "Food", "Groceries and meals"),
        ("expense", "1200", "Travel", "Transportation"),
        ("expense", "3000", "Shopping", "Clothing purchase"),
        ("expense", "800", "Entertainment", "Movie and recreation"),
        ("expense", "1500", "Education", "Online course")
    ]

    connection = get_connection()

    try:
        cursor = connection.cursor()

        for transaction_type, amount, category, description in samples:

            cursor.execute("""
                SELECT transaction_id
                FROM transactions
                WHERE transaction_type = ?
                AND description = ?
                AND transaction_date = ?
            """, (transaction_type, description, transaction_date))

            if cursor.fetchone():
                print("Already exists:", description)
                continue

            if transaction_type == "income":
                add_income(
                    amount, category, description, transaction_date
                )
            else:
                add_expense(
                    amount, category, description, transaction_date
                )

            print("Added:", description)

    finally:
        connection.close()

    # Create demonstration budgets
    set_budget("Food", "5000", month)
    set_budget("Travel", "3000", month)
    set_budget("Shopping", "4000", month)

    print("\\nSample data generation completed!")


if __name__ == "__main__":
    generate_sample_data()
