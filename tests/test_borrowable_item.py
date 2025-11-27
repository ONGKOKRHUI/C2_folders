import unittest
from src.borrowable_item import BorrowableItem

class TestBorrowableItem(unittest.TestCase):

    def setUp(self):
        """Set up a BorrowableItem instance for tests."""
        self.item = BorrowableItem()
        self.json_record = {
            "item_id": "1",
            "item_name": "Test Book",
            "item_type": "Book",
            "year": "2020",
            "number_owned": "5",
            "on_loan": "2"
        }

    def test_initialization(self):
        """Test that a new item has default 'NO DATA LOADED' values."""
        self.assertEqual(self.item._id, "NO DATA LOADED")
        self.assertEqual(self.item._name, "NO DATA LOADED")
        self.assertEqual(self.item._type, "NO DATA LOADED")
        self.assertEqual(self.item._year, "NO DATA LOADED")
        self.assertEqual(self.item._number_owned, "NO DATA LOADED")
        self.assertEqual(self.item._on_loan, "NO DATA LOADED")

    def test_load_data(self):
        """Test loading item data from a JSON-like dictionary."""
        self.item.load_data(self.json_record)
        self.assertEqual(self.item._id, 1)
        self.assertEqual(self.item._name, "Test Book")
        self.assertEqual(self.item._type, "Book")
        self.assertEqual(self.item._year, 2020)
        self.assertEqual(self.item._number_owned, 5)
        self.assertEqual(self.item._on_loan, 2)

    def test_str_representation(self):
        """Test the string representation of a BorrowableItem."""
        self.item.load_data(self.json_record)
        item_str = str(self.item)
        self.assertIn("Item 1: Test Book (Book)", item_str)
        self.assertIn("Year: 2020", item_str)
        self.assertIn("2/5 on loan", item_str)
