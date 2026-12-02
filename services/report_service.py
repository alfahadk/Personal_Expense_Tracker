
import pandas as pd
from decimal import Decimal
from database import get_connection


def get_all_transactions():
    """Retrieve all income and expense transactions."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM transactions
            ORDER BY transaction_date DESC
        """)

        records = [dict(row) for row in cursor.fetchall()]

        return records

    finally:
        connection.close()


def get_financial_summary():
    """Calculate total income, expenses and balance."""

    connection = get_all_transactions()

    total_income = Decimal("0")
    total_expenses = Decimal("0")

    for transaction in connection:

        amount = Decimal(transaction["amount"])

        if transaction["transaction_type"] == "income":
            total_income += amount

        elif transaction["transaction_type"] == "expense":
            total_expenses += amount

    balance = total_income - total_expenses

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "balance": balance
    }


def get_monthly_summary():
    """Generate month-wise income and expense summary."""

    records = get_all_transactions()

    if not records:
        return pd.DataFrame(
            columns=["month", "income", "expenses", "balance"]
        )

    df = pd.DataFrame(records)

    df["amount"] = pd.to_numeric(df["amount"])

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"]
    )

    df["month"] = df["transaction_date"].dt.to_period("M")

    summary = df.pivot_table(
        index="month",
        columns="transaction_type",
        values="amount",
        aggfunc="sum",
        fill_value=0
    )

    if "income" not in summary.columns:
        summary["income"] = 0

    if "expense" not in summary.columns:
        summary["expense"] = 0

    summary = summary.rename(
        columns={"expense": "expenses"}
    )

    summary["balance"] = (
        summary["income"] - summary["expenses"]
    )

    return summary.reset_index()


def get_category_wise_expenses():
    """Calculate total expenses for each category."""

    records = get_all_transactions()

    if not records:
        return pd.DataFrame(
            columns=["category", "total_expense"]
        )

    df = pd.DataFrame(records)

    df = df[df["transaction_type"] == "expense"].copy()

    if df.empty:
        return pd.DataFrame(
            columns=["category", "total_expense"]
        )

    df["amount"] = pd.to_numeric(df["amount"])

    result = (
        df.groupby("category")["amount"]
        .sum()
        .reset_index()
    )

    result = result.rename(
        columns={"amount": "total_expense"}
    )

    return result.sort_values(
        by="total_expense",
        ascending=False
    )


def get_highest_expense_category():
    """Find the category with the highest total spending."""

    category_data = get_category_wise_expenses()

    if category_data.empty:
        return None

    return category_data.iloc[0].to_dict()


def get_average_daily_expense():
    """Calculate average spending on days with expenses."""

    records = get_all_transactions()

    if not records:
        return Decimal("0")

    df = pd.DataFrame(records)

    df = df[df["transaction_type"] == "expense"].copy()

    if df.empty:
        return Decimal("0")

    df["amount"] = pd.to_numeric(df["amount"])

    daily_expenses = df.groupby(
        "transaction_date"
    )["amount"].sum()

    average = (
        daily_expenses.sum() / len(daily_expenses)
    )

    return Decimal(str(average))


def get_transaction_statistics():
    """Calculate transaction counts and amount statistics."""

    records = get_all_transactions()

    if not records:
        return {
            "total_transactions": 0,
            "income_transactions": 0,
            "expense_transactions": 0,
            "average_expense": Decimal("0"),
            "largest_expense": Decimal("0")
        }

    df = pd.DataFrame(records)

    income_df = df[
        df["transaction_type"] == "income"
    ]

    expense_df = df[
        df["transaction_type"] == "expense"
    ]

    expense_amounts = [
        Decimal(value)
        for value in expense_df["amount"]
    ]

    average_expense = (
        sum(expense_amounts, Decimal("0")) /
        len(expense_amounts)
        if expense_amounts else Decimal("0")
    )

    largest_expense = (
        max(expense_amounts)
        if expense_amounts else Decimal("0")
    )

    return {
        "total_transactions": len(df),
        "income_transactions": len(income_df),
        "expense_transactions": len(expense_df),
        "average_expense": average_expense,
        "largest_expense": largest_expense
    }


def generate_financial_report():
    """Generate a complete financial report."""

    summary = get_financial_summary()

    highest_category = get_highest_expense_category()

    statistics = get_transaction_statistics()

    print("\n========== FINANCIAL REPORT ==========")

    print("Total Income: INR", summary["total_income"])

    print("Total Expenses: INR", summary["total_expenses"])

    print("Current Balance: INR", summary["balance"])

    print(
        "Average Daily Expense: INR",
        round(get_average_daily_expense(), 2)
    )

    if highest_category:
        print(
            "Highest Spending Category:",
            highest_category["category"]
        )

    print("\nTransaction Statistics:")

    for key, value in statistics.items():
        print(key, ":", value)

    print("\nMonthly Summary:")

    print(get_monthly_summary().to_string(index=False))

    print("\nCategory-wise Expenses:")

    print(get_category_wise_expenses().to_string(index=False))

    print("\n======================================")


