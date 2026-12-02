
from datetime import datetime
from decimal import Decimal, InvalidOperation


class Transaction:

    def __init__(
        self,
        transaction_type,
        amount,
        category,
        description,
        transaction_date
    ):

        if transaction_type not in ("income", "expense"):
            raise ValueError("Invalid transaction type")

        try:
            amount = Decimal(str(amount))
        except (InvalidOperation, ValueError):
            raise ValueError("Invalid amount")

        if not amount.is_finite() or amount <= 0:
            raise ValueError("Amount must be greater than zero")

        if amount.as_tuple().exponent < -2:
            raise ValueError("Maximum two decimal places allowed")

        try:
            datetime.strptime(transaction_date, "%Y-%m-%d")
        except (ValueError, TypeError):
            raise ValueError("Date must be in YYYY-MM-DD format")

        if not category or not category.strip():
            raise ValueError("Category cannot be empty")

        self.transaction_type = transaction_type
        self.amount = amount
        self.category = category.strip()
        self.description = description.strip() if description else ""
        self.transaction_date = transaction_date

    def __str__(self):

        return (
            f"{self.transaction_type.upper()} | "
            f"INR {self.amount} | "
            f"{self.category} | "
            f"{self.transaction_date}"
        )
