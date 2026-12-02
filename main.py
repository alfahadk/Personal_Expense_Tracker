
import os
import pandas as pd
from datetime import date

from database import initialize_database, get_connection
from services import expense_service
from services import income_service
from services import report_service
from services import budget_service

from utils import validators
from utils import helpers

from config import APP_NAME


# ==========================================
# 1. APPLICATION INITIALIZATION
# ==========================================

def initialize_app():

    initialize_database()

    print("\n" + "=" * 55)
    print(APP_NAME.center(55))
    print("=" * 55)

    print("Application initialized successfully!")


# ==========================================
# 2. ADD INCOME
# ==========================================

def add_income_menu():

    helpers.display_title("ADD INCOME")

    try:

        categories = [
            item["category_name"]
            for item in __import__(
                "database"
            ).get_all_categories("income")
        ]

        print("Available categories:", ", ".join(categories))

        amount = validators.validate_amount(
            input("Enter income amount: ")
        )

        category = validators.validate_category(
            input("Enter income category: ")
        )

        description = input("Enter description: ")

        transaction_date = validators.validate_date(
            input(
                "Enter date (YYYY-MM-DD) "
                f"[default {date.today()}]: "
            ) or str(date.today())
        )

        transaction_id = income_service.add_income(
            amount,
            category,
            description,
            transaction_date
        )

        print("\nIncome added successfully!")
        print("Transaction ID:", transaction_id)

    except (ValueError, Exception) as error:
        print("Error:", error)


# ==========================================
# 3. ADD EXPENSE
# ==========================================

def add_expense_menu():

    helpers.display_title("ADD EXPENSE")

    try:

        categories = [
            item["category_name"]
            for item in __import__(
                "database"
            ).get_all_categories("expense")
        ]

        print("Available categories:", ", ".join(categories))

        amount = validators.validate_amount(
            input("Enter expense amount: ")
        )

        category = validators.validate_category(
            input("Enter expense category: ")
        )

        description = input("Enter description: ")

        transaction_date = validators.validate_date(
            input(
                "Enter date (YYYY-MM-DD) "
                f"[default {date.today()}]: "
            ) or str(date.today())
        )

        transaction_id = expense_service.add_expense(
            amount,
            category,
            description,
            transaction_date
        )

        print("\nExpense added successfully!")
        print("Transaction ID:", transaction_id)

    except (ValueError, Exception) as error:
        print("Error:", error)


# ==========================================
# 4. VIEW ALL TRANSACTIONS
# ==========================================

def view_transactions():

    helpers.display_title("ALL TRANSACTIONS")

    transactions = report_service.get_all_transactions()

    helpers.display_transactions(transactions)


# ==========================================
# 5. SEARCH TRANSACTION
# ==========================================

def search_transaction():

    helpers.display_title("SEARCH TRANSACTION")

    try:

        transaction_id = validators.validate_transaction_id(
            input("Enter transaction ID: ")
        )

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT *
                FROM transactions
                WHERE transaction_id = ?
            """, (transaction_id,))

            result = cursor.fetchone()

        finally:
            connection.close()

        if result:

            helpers.display_transactions([dict(result)])

        else:

            print("Transaction not found!")

    except (ValueError, Exception) as error:
        print("Error:", error)


# ==========================================
# 6. UPDATE TRANSACTION
# ==========================================

def update_transaction():

    helpers.display_title("UPDATE TRANSACTION")

    try:

        transaction_id = validators.validate_transaction_id(
            input("Enter transaction ID: ")
        )

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT *
                FROM transactions
                WHERE transaction_id = ?
            """, (transaction_id,))

            result = cursor.fetchone()

        finally:
            connection.close()

        if not result:

            print("Transaction not found!")
            return

        transaction = dict(result)

        print("\nCurrent transaction:")
        helpers.display_transactions([transaction])

        print("\nPress Enter to keep the existing value.")

        amount_input = input(
            f"New amount [{transaction['amount']}]: "
        )

        category_input = input(
            f"New category [{transaction['category']}]: "
        )

        description_input = input(
            f"New description [{transaction['description'] or ''}]: "
        )

        date_input = input(
            f"New date [{transaction['transaction_date']}]: "
        )

        amount = validators.validate_amount(
            amount_input or transaction["amount"]
        )

        category = validators.validate_category(
            category_input or transaction["category"]
        )

        description = (
            description_input
            if description_input
            else transaction["description"] or ""
        )

        transaction_date = validators.validate_date(
            date_input or transaction["transaction_date"]
        )

        if transaction["transaction_type"] == "income":

            updated = income_service.update_income(
                transaction_id,
                amount,
                category,
                description,
                transaction_date
            )

        else:

            updated = expense_service.update_expense(
                transaction_id,
                amount,
                category,
                description,
                transaction_date
            )

        if updated:
            print("Transaction updated successfully!")
        else:
            print("Transaction could not be updated.")

    except (ValueError, Exception) as error:
        print("Error:", error)


# ==========================================
# 7. DELETE TRANSACTION
# ==========================================

def delete_transaction():

    helpers.display_title("DELETE TRANSACTION")

    try:

        transaction_id = validators.validate_transaction_id(
            input("Enter transaction ID: ")
        )

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT *
                FROM transactions
                WHERE transaction_id = ?
            """, (transaction_id,))

            result = cursor.fetchone()

        finally:
            connection.close()

        if not result:

            print("Transaction not found!")
            return

        transaction = dict(result)

        helpers.display_transactions([transaction])

        if not helpers.confirm_action(
            "Are you sure you want to delete this transaction?"
        ):
            print("Deletion cancelled.")
            return

        if transaction["transaction_type"] == "income":

            deleted = income_service.delete_income(transaction_id)

        else:

            deleted = expense_service.delete_expense(transaction_id)

        if deleted:
            print("Transaction deleted successfully!")
        else:
            print("Transaction could not be deleted.")

    except (ValueError, Exception) as error:
        print("Error:", error)


# ==========================================
# 8. FINANCIAL SUMMARY
# ==========================================

def financial_summary():

    helpers.display_title("FINANCIAL SUMMARY")

    summary = report_service.get_financial_summary()

    print("Total Income:",
          helpers.format_currency(summary["total_income"]))

    print("Total Expenses:",
          helpers.format_currency(summary["total_expenses"]))

    print("Current Balance:",
          helpers.format_currency(summary["balance"]))

    income = summary["total_income"]

    if income > 0:

        savings_rate = (
            summary["balance"] / income
        ) * 100

        print("Savings Rate:", f"{savings_rate:.2f}%")

    else:

        print("Savings Rate: Not available")


# ==========================================
# 9. MONTHLY REPORT
# ==========================================

def monthly_report():

    helpers.display_title("MONTHLY FINANCIAL REPORT")

    try:

        month = validators.validate_month(
            input("Enter month (YYYY-MM): ")
        )

        monthly_data = report_service.get_monthly_summary()

        if monthly_data.empty:

            print("No transaction records found.")
            return

        result = monthly_data[
            monthly_data["month"].astype(str) == month
        ]

        if result.empty:

            print("No transactions found for this month.")

        else:

            print(result.to_string(index=False))

    except ValueError as error:
        print("Error:", error)


# ==========================================
# 10. CATEGORY ANALYSIS
# ==========================================

def category_analysis():

    helpers.display_title("CATEGORY-WISE EXPENSE ANALYSIS")

    result = report_service.get_category_wise_expenses()

    if result.empty:

        print("No expense records found.")
        return

    print(result.to_string(index=False))

    highest = report_service.get_highest_expense_category()

    if highest:

        print("\nHighest spending category:",
              highest["category"])

        print("Total spending:",
              helpers.format_currency(highest["total_expense"]))


# ==========================================
# 11. BUDGET MANAGEMENT
# ==========================================

def budget_management():

    while True:

        helpers.display_menu(
            "BUDGET MANAGEMENT",
            [
                "Set Monthly Budget",
                "View Budgets",
                "Check Budget Status",
                "Update Budget",
                "Delete Budget",
                "Back to Main Menu"
            ]
        )

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":

                category = validators.validate_category(
                    input("Enter expense category: ")
                )

                amount = validators.validate_amount(
                    input("Enter monthly budget: ")
                )

                month = validators.validate_month(
                    input("Enter month (YYYY-MM): ")
                )

                budget_service.set_budget(
                    category, amount, month
                )

                print("Budget saved successfully!")

            elif choice == "2":

                month = validators.validate_month(
                    input("Enter month (YYYY-MM): ")
                )

                budgets = budget_service.get_all_budgets(month)

                for budget in budgets:
                    print(budget)

                if not budgets:
                    print("No budgets found.")

            elif choice == "3":

                month = validators.validate_month(
                    input("Enter month (YYYY-MM): ")
                )

                results = budget_service.get_budget_status(month)

                for item in results:

                    print("\nCategory:", item["category"])
                    print("Budget:", item["budget"])
                    print("Spent:", item["spent"])
                    print("Remaining:", item["remaining"])
                    print("Status:", item["status"])

                summary = budget_service.get_total_budget_summary(month)

                print("\nTOTAL BUDGET:",
                      helpers.format_currency(summary["total_budget"]))

                print("TOTAL SPENT:",
                      helpers.format_currency(summary["total_spent"]))

                print("REMAINING:",
                      helpers.format_currency(summary["remaining"]))

                if not results:
                    print("No budgets found for this month.")

            elif choice == "4":

                category = validators.validate_category(
                    input("Enter category: ")
                )

                amount = validators.validate_amount(
                    input("Enter new budget amount: ")
                )

                month = validators.validate_month(
                    input("Enter month (YYYY-MM): ")
                )

                result = budget_service.update_budget(
                    category, amount, month
                )

                print("Budget updated!" if result else "Budget not found.")

            elif choice == "5":

                category = validators.validate_category(
                    input("Enter category: ")
                )

                month = validators.validate_month(
                    input("Enter month (YYYY-MM): ")
                )

                if helpers.confirm_action("Delete this budget?"):

                    result = budget_service.delete_budget(
                        category, month
                    )

                    print("Budget deleted!" if result else "Budget not found.")

            elif choice == "6":

                break

            else:

                print("Invalid choice!")

        except (ValueError, Exception) as error:

            print("Error:", error)


# ==========================================
# 12. EXPORT TRANSACTIONS TO CSV
# ==========================================

def export_transactions():

    helpers.display_title("EXPORT TRANSACTIONS")

    try:

        records = report_service.get_all_transactions()

        if not records:

            print("No transactions available to export.")
            return

        export_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "exports"
        )

        os.makedirs(export_path, exist_ok=True)

        df = pd.DataFrame(records)

        filename = os.path.join(
            export_path,
            "transactions.csv"
        )

        df.to_csv(filename, index=False, encoding="utf-8-sig")

        print("Transactions exported successfully!")

        print("File location:", filename)

        print("Total records exported:", len(df))

    except Exception as error:

        print("Export failed:", error)


# ==========================================
# 13. MAIN MENU
# ==========================================

def main():

    initialize_app()

    while True:

        helpers.display_menu(
            APP_NAME,
            [
                "Add Income",
                "Add Expense",
                "View All Transactions",
                "Search Transaction",
                "Update Transaction",
                "Delete Transaction",
                "Financial Summary",
                "Monthly Report",
                "Category-wise Analysis",
                "Budget Management",
                "Export Transactions",
                "Exit"
            ]
        )

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                add_income_menu()

            elif choice == "2":

                add_expense_menu()

            elif choice == "3":

                view_transactions()

            elif choice == "4":

                search_transaction()

            elif choice == "5":

                update_transaction()

            elif choice == "6":

                delete_transaction()

            elif choice == "7":

                financial_summary()

            elif choice == "8":

                monthly_report()

            elif choice == "9":

                category_analysis()

            elif choice == "10":

                budget_management()

            elif choice == "11":

                export_transactions()

            elif choice == "12":

                print("\nThank you for using Personal Expense Tracker!")
                print("Application closed.")
                break

            else:

                print("Invalid choice. Select 1-12.")

        except Exception as error:

            print("Application error:", error)

        if choice != "12":
            helpers.pause()


# ==========================================
# 14. APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\nApplication interrupted by user.")

