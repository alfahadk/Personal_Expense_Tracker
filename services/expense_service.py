
from decimal import Decimal
from database import get_connection
from models.transaction import Transaction


def add_expense(amount, category, description, transaction_date):
    """Add a new expense to the database."""

    transaction = Transaction(
        "expense",
        amount,
        category,
        description,
        transaction_date
    )

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Validate expense category
        cursor.execute("""
            SELECT category_id
            FROM categories
            WHERE category_name = ?
            AND category_type = 'expense'
        """, (transaction.category,))

        if not cursor.fetchone():
            raise ValueError("Invalid expense category")

        cursor.execute("""
            INSERT INTO transactions (
                transaction_type,
                amount,
                category,
                description,
                transaction_date
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            transaction.transaction_type,
            str(transaction.amount),
            transaction.category,
            transaction.description,
            transaction.transaction_date
        ))

        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_all_expenses():
    """Retrieve all expense transactions."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM transactions
            WHERE transaction_type = 'expense'
            ORDER BY transaction_date DESC, transaction_id DESC
        """)

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def get_expense_by_id(transaction_id):
    """Retrieve an expense using its transaction ID."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM transactions
            WHERE transaction_id = ?
            AND transaction_type = 'expense'
        """, (transaction_id,))

        result = cursor.fetchone()

        return dict(result) if result else None

    finally:
        connection.close()


def update_expense(
    transaction_id,
    amount,
    category,
    description,
    transaction_date
):
    """Update an existing expense."""

    transaction = Transaction(
        "expense",
        amount,
        category,
        description,
        transaction_date
    )

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Validate category
        cursor.execute("""
            SELECT category_id
            FROM categories
            WHERE category_name = ?
            AND category_type = 'expense'
        """, (transaction.category,))

        if not cursor.fetchone():
            raise ValueError("Invalid expense category")

        cursor.execute("""
            UPDATE transactions
            SET amount = ?,
                category = ?,
                description = ?,
                transaction_date = ?
            WHERE transaction_id = ?
            AND transaction_type = 'expense'
        """, (
            str(transaction.amount),
            transaction.category,
            transaction.description,
            transaction.transaction_date,
            transaction_id
        ))

        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def delete_expense(transaction_id):
    """Delete an expense using its transaction ID."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM transactions
            WHERE transaction_id = ?
            AND transaction_type = 'expense'
        """, (transaction_id,))

        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_expenses_by_category(category):
    """Retrieve expenses belonging to a particular category."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM transactions
            WHERE transaction_type = 'expense'
            AND category = ?
            ORDER BY transaction_date DESC
        """, (category,))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()
