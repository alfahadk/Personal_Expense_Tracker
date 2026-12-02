
from datetime import datetime
from decimal import Decimal, InvalidOperation


def validate_amount(amount):
    """Validate monetary amount."""

    try:
        value = Decimal(str(amount).strip())

    except (InvalidOperation, ValueError):
        raise ValueError("Enter a valid numeric amount.")

    if not value.is_finite() or value <= 0:
        raise ValueError("Amount must be greater than zero.")

    if value.as_tuple().exponent < -2:
        raise ValueError("Maximum two decimal places allowed.")

    return value


def validate_date(date_value):
    """Validate date in YYYY-MM-DD format."""

    try:
        datetime.strptime(date_value, "%Y-%m-%d")
        return date_value

    except (ValueError, TypeError):
        raise ValueError("Date must be YYYY-MM-DD.")


def validate_month(month):
    """Validate month in YYYY-MM format."""

    try:
        datetime.strptime(month, "%Y-%m")
        return month

    except (ValueError, TypeError):
        raise ValueError("Month must be YYYY-MM.")


def validate_transaction_id(transaction_id):
    """Validate transaction ID."""

    try:
        transaction_id = int(transaction_id)

    except (ValueError, TypeError):
        raise ValueError("Transaction ID must be an integer.")

    if transaction_id <= 0:
        raise ValueError("Transaction ID must be positive.")

    return transaction_id


def validate_transaction_type(transaction_type):
    """Validate income or expense."""

    transaction_type = transaction_type.strip().lower()

    if transaction_type not in ("income", "expense"):
        raise ValueError("Type must be income or expense.")

    return transaction_type


def validate_category(category):
    """Validate category input."""

    if not isinstance(category, str) or not category.strip():
        raise ValueError("Category cannot be empty.")

    return category.strip()
