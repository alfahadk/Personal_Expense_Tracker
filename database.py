
import sqlite3
from config import DATABASE_PATH


def get_connection():
    """Create and return a SQLite database connection."""

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """Create all required database tables."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # 1. Transactions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_type TEXT NOT NULL
                    CHECK(transaction_type IN ('income', 'expense')),
                amount TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                transaction_date TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 2. Categories table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                category_id INTEGER PRIMARY KEY AUTOINCREMENT,
                category_name TEXT NOT NULL UNIQUE,
                category_type TEXT NOT NULL
                    CHECK(category_type IN ('income', 'expense'))
            )
        """)

        # 3. Budgets table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                budget_id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                monthly_limit TEXT NOT NULL,
                month TEXT NOT NULL,
                UNIQUE(category, month)
            )
        """)

        # Default expense categories
        expense_categories = [
            "Food",
            "Travel",
            "Shopping",
            "Entertainment",
            "Healthcare",
            "Education",
            "Bills",
            "Other"
        ]

        # Default income categories
        income_categories = [
            "Salary",
            "Freelancing",
            "Business",
            "Investment",
            "Other"
        ]

        # Insert expense categories
        for category in expense_categories:

            cursor.execute("""
                INSERT OR IGNORE INTO categories
                (category_name, category_type)
                VALUES (?, ?)
            """, (category, "expense"))

        # Insert income categories
        for category in income_categories:

            cursor.execute("""
                INSERT OR IGNORE INTO categories
                (category_name, category_type)
                VALUES (?, ?)
            """, (category, "income"))

        connection.commit()

        print("Database initialized successfully!")

    except sqlite3.Error as error:

        connection.rollback()

        print("Database error:", error)

        raise

    finally:

        connection.close()


def get_all_categories(category_type=None):
    """Retrieve categories, optionally filtered by type."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        if category_type:
            cursor.execute("""
                SELECT * FROM categories
                WHERE category_type = ?
                ORDER BY category_name
            """, (category_type,))

        else:
            cursor.execute("""
                SELECT * FROM categories
                ORDER BY category_type, category_name
            """)

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
