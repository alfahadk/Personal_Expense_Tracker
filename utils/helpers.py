
from decimal import Decimal


def format_currency(amount):
    """Format amount as Indian Rupees."""

    return f"INR {Decimal(str(amount)):,.2f}"


def display_title(title):
    """Display formatted section heading."""

    print("\\n" + "=" * 50)
    print(title.center(50))
    print("=" * 50)


def display_message(message):
    """Display application message."""

    print("\\n" + str(message))


def display_transactions(transactions):
    """Display transaction records."""

    if not transactions:
        print("No transactions found.")
        return

    print("-" * 100)

    print(
        f"{'ID':<6}"
        f"{'TYPE':<12}"
        f"{'AMOUNT':<16}"
        f"{'CATEGORY':<18}"
        f"{'DATE':<15}"
        f"{'DESCRIPTION':<30}"
    )

    print("-" * 100)

    for transaction in transactions:

        print(
            f"{transaction['transaction_id']:<6}"
            f"{transaction['transaction_type']:<12}"
            f"{format_currency(transaction['amount']):<16}"
            f"{transaction['category']:<18}"
            f"{transaction['transaction_date']:<15}"
            f"{(transaction['description'] or '')[:29]:<30}"
        )

    print("-" * 100)


def pause():
    """Pause until user presses Enter."""

    input("\\nPress Enter to continue...")


def confirm_action(message):
    """Ask user for confirmation."""

    answer = input(f"{message} (y/n): ").strip().lower()

    return answer == "y"


def display_menu(title, options):
    """Display a numbered menu."""

    display_title(title)

    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")
