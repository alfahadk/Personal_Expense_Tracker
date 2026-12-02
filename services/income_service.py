
from database import get_connection
from models.transaction import Transaction


def add_income(amount, category, description, transaction_date):
    """Add a new income transaction."""

    transaction = Transaction(
        "income", amount, category, description, transaction_date
    )

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT category_id
            FROM categories
            WHERE category_name = ?
            AND category_type = 'income'
        """, (transaction.category,))

        if not cursor.fetchone():
            raise ValueError("Invalid income category")

        cursor.execute("""
            INSERT INTO transactions (
                transaction_type, amount, category,
                description, transaction_date
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            "income",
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


def get_all_income():
    """Retrieve all income transactions."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM transactions
            WHERE transaction_type = 'income'
            ORDER BY transaction_date DESC, transaction_id DESC
        """)

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def get_income_by_id(transaction_id):
    """Find income using transaction ID."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM transactions
            WHERE transaction_id = ?
            AND transaction_type = 'income'
        """, (transaction_id,))

        result = cursor.fetchone()

        return dict(result) if result else None

    finally:
        connection.close()


def update_income(
    transaction_id,
    amount,
    category,
    description,
    transaction_date
):
    """Update an existing income transaction."""

    transaction = Transaction(
        "income", amount, category, description, transaction_date
    )

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT category_id
            FROM categories
            WHERE category_name = ?
            AND category_type = 'income'
        """, (transaction.category,))

        if not cursor.fetchone():
            raise ValueError("Invalid income category")

        cursor.execute("""
            UPDATE transactions
            SET amount = ?,
                category = ?,
                description = ?,
                transaction_date = ?
            WHERE transaction_id = ?
            AND transaction_type = 'income'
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


def delete_income(transaction_id):
    """Delete an income transaction."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM transactions
            WHERE transaction_id = ?
            AND transaction_type = 'income'
        """, (transaction_id,))

        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_income_by_category(category):
    """Filter income by category."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM transactions
            WHERE transaction_type = 'income'
            AND category = ?
            ORDER BY transaction_date DESC
        """, (category,))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()
