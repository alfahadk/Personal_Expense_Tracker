
import unittest
import os
import sys
from datetime import date

# Add project directory to Python path
PROJECT_PATH = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_PATH not in sys.path:
    sys.path.insert(0, PROJECT_PATH)

from database import initialize_database
from models.transaction import Transaction

from services import expense_service
from services import income_service
from services import report_service
from services import budget_service


class TestPersonalExpenseTracker(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        initialize_database()

    def setUp(self):

        self.test_date = str(date.today())

        self.income_id = income_service.add_income(
            "10000",
            "Salary",
            "Automated test income",
            self.test_date
        )

        self.expense_id = expense_service.add_expense(
            "500",
            "Food",
            "Automated test expense",
            self.test_date
        )

    def tearDown(self):

        income_service.delete_income(self.income_id)

        expense_service.delete_expense(self.expense_id)

        budget_service.delete_budget(
            "Food",
            "2099-12"
        )

    # Test 1: Add income

    def test_add_income(self):

        result = income_service.get_income_by_id(
            self.income_id
        )

        self.assertIsNotNone(result)

        self.assertEqual(
            result["transaction_type"],
            "income"
        )

    # Test 2: Add expense

    def test_add_expense(self):

        result = expense_service.get_expense_by_id(
            self.expense_id
        )

        self.assertIsNotNone(result)

        self.assertEqual(
            result["transaction_type"],
            "expense"
        )

    # Test 3: Update expense

    def test_update_expense(self):

        result = expense_service.update_expense(
            self.expense_id,
            "800",
            "Food",
            "Updated test expense",
            self.test_date
        )

        self.assertTrue(result)

        updated = expense_service.get_expense_by_id(
            self.expense_id
        )

        self.assertEqual(updated["amount"], "800")

    # Test 4: Update income

    def test_update_income(self):

        result = income_service.update_income(
            self.income_id,
            "12000",
            "Salary",
            "Updated test income",
            self.test_date
        )

        self.assertTrue(result)

        updated = income_service.get_income_by_id(
            self.income_id
        )

        self.assertEqual(updated["amount"], "12000")

    # Test 5: Delete expense

    def test_delete_expense(self):

        result = expense_service.delete_expense(
            self.expense_id
        )

        self.assertTrue(result)

        self.assertIsNone(
            expense_service.get_expense_by_id(
                self.expense_id
            )
        )

    # Test 6: Delete income

    def test_delete_income(self):

        result = income_service.delete_income(
            self.income_id
        )

        self.assertTrue(result)

        self.assertIsNone(
            income_service.get_income_by_id(
                self.income_id
            )
        )

    # Test 7: Financial summary

    def test_financial_summary(self):

        summary = report_service.get_financial_summary()

        self.assertIn("total_income", summary)

        self.assertIn("total_expenses", summary)

        self.assertIn("balance", summary)

    # Test 8: Monthly report

    def test_monthly_summary(self):

        summary = report_service.get_monthly_summary()

        self.assertFalse(summary.empty)

        self.assertIn("income", summary.columns)

        self.assertIn("expenses", summary.columns)

    # Test 9: Budget management

    def test_budget_management(self):

        result = budget_service.set_budget(
            "Food",
            "5000",
            "2099-12"
        )

        self.assertTrue(result)

        budgets = budget_service.get_all_budgets(
            "2099-12"
        )

        self.assertTrue(len(budgets) > 0)

    # Test 10: Invalid transaction amount

    def test_invalid_transaction_amount(self):

        with self.assertRaises(ValueError):

            Transaction(
                "expense",
                "-500",
                "Food",
                "Invalid transaction",
                self.test_date
            )

    # Test 11: Invalid transaction date

    def test_invalid_transaction_date(self):

        with self.assertRaises(ValueError):

            Transaction(
                "expense",
                "500",
                "Food",
                "Invalid date",
                "2026-15-45"
            )

    # Test 12: Category-wise analysis

    def test_category_analysis(self):

        result = report_service.get_category_wise_expenses()

        self.assertIsNotNone(result)

        self.assertIn("category", result.columns)


if __name__ == "__main__":

    unittest.main()
