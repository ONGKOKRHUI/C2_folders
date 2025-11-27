import unittest
from datetime import datetime
from src.loan import Loan
from src.borrowable_item import BorrowableItem

class TestLoan(unittest.TestCase):

    def setUp(self):
        """Set up a mock item and a due date for tests."""
        self.mock_item = BorrowableItem()
        self.mock_item._id = 101
        self.mock_item._name = "Hammer"
        self.mock_item._type = "Carpentry tool"
        
        self.due_date = datetime.strptime("25/12/2025", '%d/%m/%Y')

    def test_initialization(self):
        """Test that a Loan instance correctly stores its item and due date."""
        loan = Loan(self.mock_item, self.due_date)
        self.assertEqual(loan._item, self.mock_item)
        self.assertEqual(loan._due_date, self.due_date)

    def test_str_representation(self):
        """Test the string representation of a Loan."""
        loan = Loan(self.mock_item, self.due_date)
        expected_str = "Item 101: Hammer (Carpentry tool); due 25/12/2025"
        self.assertEqual(str(loan), expected_str)