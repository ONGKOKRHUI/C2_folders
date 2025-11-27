import unittest
from datetime import datetime
from src.patron import Patron
from src.borrowable_item import BorrowableItem
from src.loan import Loan

class TestPatron(unittest.TestCase):

    def setUp(self):
        """Set up a mock catalogue and a Patron instance for tests."""
        self.patron = Patron()
        
        # Create mock borrowable items for the catalogue
        self.item1 = BorrowableItem()
        self.item1.load_data({"item_id": 1, "item_name": "Test Book", "item_type": "Book", "year": 2020, "number_owned": 1, "on_loan": 0})
        
        self.item2 = BorrowableItem()
        self.item2.load_data({"item_id": 2, "item_name": "Test Tool", "item_type": "Gardening tool", "year": 2021, "number_owned": 2, "on_loan": 1})

        self.mock_catalogue = [self.item1, self.item2]
        
        self.json_record = {
            "patron_id": "101",
            "name": "John Doe",
            "age": "30",
            "outstanding_fees": "5.00",
            "gardening_tool_training": True,
            "carpentry_tool_training": False,
            "makerspace_training": True,
            "loans": [{"item": "2", "due": "25/12/2025"}]
        }

    def test_initialization(self):
        """Test that a new Patron has default 'NO DATA LOADED' values."""
        self.assertEqual(self.patron._id, "NO DATA LOADED")
        self.assertEqual(self.patron._name, "NO DATA LOADED")
        self.assertEqual(len(self.patron._loans), 0)

    def test_load_data(self):
        """Test loading patron data from a JSON-like dictionary."""
        self.patron.load_data(self.json_record, self.mock_catalogue)
        self.assertEqual(self.patron._id, 101)
        self.assertEqual(self.patron._name, "John Doe")
        self.assertEqual(self.patron._age, 30)
        self.assertEqual(self.patron._outstanding_fees, 5.00)
        self.assertTrue(self.patron._gardening_tool_training)
        self.assertFalse(self.patron._carpentry_tool_training)
        self.assertTrue(self.patron._makerspace_training)
        self.assertEqual(len(self.patron._loans), 1)
        self.assertEqual(self.patron._loans[0]._item._id, 2)

    def test_load_loans_item_not_found(self):
        """Test loading loans when an item ID from the record is not in the catalogue."""
        invalid_loan_record = [{"item": "999", "due": "01/01/2026"}]
        loans = self.patron.load_loans(invalid_loan_record, self.mock_catalogue)
        self.assertEqual(len(loans), 0)

    def test_find_loan(self):
        """Test finding a loan by item ID."""
        due_date = datetime.strptime("10/10/2025", '%d/%m/%Y')
        loan = Loan(self.item1, due_date)
        self.patron._loans = [loan]
        
        found_loan = self.patron.find_loan(1)
        self.assertIsNotNone(found_loan)
        self.assertEqual(found_loan._item._id, 1)

        not_found_loan = self.patron.find_loan(999)
        self.assertIsNone(not_found_loan)

    def test_set_new_patron_data(self):
        """Test setting up a brand new patron."""
        self.patron.set_new_patron_data(201, "Jane Smith", 25)
        self.assertEqual(self.patron._id, 201)
        self.assertEqual(self.patron._name, "Jane Smith")
        self.assertEqual(self.patron._age, 25)
        self.assertEqual(self.patron._outstanding_fees, 0.0)
        self.assertFalse(self.patron._gardening_tool_training)
        self.assertFalse(self.patron._carpentry_tool_training)
        self.assertFalse(self.patron._makerspace_training)
        self.assertEqual(len(self.patron._loans), 0)

    def test_str_representation(self):
        """Test the string representation of a Patron."""
        # Test patron with all trainings and multiple loans
        self.patron.set_new_patron_data(1, "Test Patron", 40)
        self.patron._gardening_tool_training = True
        self.patron._carpentry_tool_training = True
        self.patron._makerspace_training = True
        self.patron._outstanding_fees = 15.50
        due_date = datetime.strptime("01/01/2026", '%d/%m/%Y')
        self.patron._loans.append(Loan(self.item1, due_date))
        self.patron._loans.append(Loan(self.item2, due_date))

        patron_str = str(self.patron)
        self.assertIn("Patron 1: Test Patron (aged 40)", patron_str)
        self.assertIn("Outstanding fees: $15.5", patron_str)
        self.assertIn(" - gardening tools", patron_str)
        self.assertIn(" - carpentry tools", patron_str)
        self.assertIn(" - makerspace", patron_str)
        self.assertIn("2 active loans:", patron_str)

        # Test patron with no training and no loans
        minimal_patron = Patron()
        minimal_patron.set_new_patron_data(2, "Minimal Patron", 20)
        patron_str_minimal = str(minimal_patron)
        self.assertIn("Completed training: NONE", patron_str_minimal)
        self.assertIn("No current loans", patron_str_minimal)
