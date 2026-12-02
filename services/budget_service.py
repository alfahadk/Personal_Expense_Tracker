
from decimal import Decimal, InvalidOperation
from datetime import datetime
from database import get_connection


def validate_budget(amount, month):
    """Validate budget amount and month."""

    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, ValueError):
        raise ValueError("Invalid budget amount")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Budget must be greater than zero")

    if amount.as_tuple().exponent < -2:
        raise ValueError("Maximum two decimal places allowed")

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        raise ValueError("Month must be YYYY-MM format")

    return amount


def set_budget(category, monthly_limit, month):
    """Create a monthly budget for an expense category."""

    if not category or not category.strip():
        raise ValueError("Category cannot be empty")

    category = category.strip()
    monthly_limit = validate_budget(monthly_limit, month)

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT category_id
            FROM categories
            WHERE category_name = ?
            AND category_type = 'expense'
        """, (category,))

        if not cursor.fetchone():
            raise ValueError("Invalid expense category")

        cursor.execute("""
            INSERT INTO budgets (
                category, monthly_limit, month
            )
            VALUES (?, ?, ?)
            ON CONFLICT(category, month)
            DO UPDATE SET monthly_limit = excluded.monthly_limit
        """, (category, str(monthly_limit), month))

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_all_budgets(month=None):
    """Retrieve all budgets or budgets for a particular month."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        if month:
            cursor.execute("""
                SELECT *
                FROM budgets
                WHERE month = ?
                ORDER BY category
            """, (month,))
        else:
            cursor.execute("""
                SELECT *
                FROM budgets
                ORDER BY month DESC, category
            """)

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def update_budget(category, monthly_limit, month):
    """Update an existing monthly budget."""

    monthly_limit = validate_budget(monthly_limit, month)

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE budgets
            SET monthly_limit = ?
            WHERE category = ?
            AND month = ?
        """, (str(monthly_limit), category, month))

        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def delete_budget(category, month):
    """Delete a monthly budget."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM budgets
            WHERE category = ?
            AND month = ?
        """, (category, month))

        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_budget_status(month):
    """Compare monthly budgets against actual expenses."""

    budgets = get_all_budgets(month)

    connection = get_connection()

    try:
        cursor = connection.cursor()

        results = []

        for budget in budgets:

            cursor.execute("""
                SELECT COALESCE(SUM(CAST(amount AS NUMERIC)), 0)
                FROM transactions
                WHERE transaction_type = 'expense'
                AND category = ?
                AND substr(transaction_date, 1, 7) = ?
            """, (budget["category"], month))

            spent = Decimal(str(cursor.fetchone()[0]))

            budget_limit = Decimal(budget["monthly_limit"])

            remaining = budget_limit - spent

            if spent > budget_limit:
                status = "OVER BUDGET"

            elif spent == budget_limit:
                status = "LIMIT REACHED"

            else:
                status = "WITHIN BUDGET"

            results.append({
                "category": budget["category"],
                "budget": budget_limit,
                "spent": spent,
                "remaining": remaining,
                "status": status
            })

        return results

    finally:
        connection.close()


def get_total_budget_summary(month):
    """Calculate total monthly budget and spending."""

    results = get_budget_status(month)

    total_budget = sum(
        (item["budget"] for item in results),
        Decimal("0")
    )

    total_spent = sum(
        (item["spent"] for item in results),
        Decimal("0")
    )

    remaining = total_budget - total_spent

    return {
        "month": month,
        "total_budget": total_budget,
        "total_spent": total_spent,
        "remaining": remaining,
        "categories": len(results)
    }
