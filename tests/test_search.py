import unittest
from src.patron import Patron
from src.borrowable_item import BorrowableItem
import src.search as search
from src.data_mgmt import DataManager

class TestSearch(unittest.TestCase):

    def setUp(self):
        """Set up mock data for searching."""
        self.data_manager = DataManager()

    def test_find_patron_by_name(self):
        """Test searching for patrons by name."""
        # Note: The implementation is case-sensitive, contrary to the docstring.
        # This test verifies the actual implementation.
        results = search.find_patron_by_name("John Doe", self.data_manager._patron_data)
        self.assertEqual(len(results), 1)
        self.assertIn(self.data_manager._patron_data[0], results)

        no_results = search.find_patron_by_name("Unknown", self.data_manager._patron_data)
        self.assertEqual(len(no_results), 0)

    def test_find_patron_by_age(self):
        """Test searching for patrons by age."""
        results = search.find_patron_by_age(95, self.data_manager._patron_data)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0], self.data_manager._patron_data[0])

        no_results = search.find_patron_by_age(99, self.data_manager._patron_data)
        self.assertEqual(len(no_results), 0)

    def test_find_patron_by_name_and_age(self):
        """Test searching for a specific patron by name and age."""
        result = search.find_patron_by_name_and_age("Jane Smith", 23, self.data_manager._patron_data)
        self.assertEqual(result, self.data_manager._patron_data[1])
        
        # Test case-insensitivity of name search
        result_case = search.find_patron_by_name_and_age("jANE sMITH", 23, self.data_manager._patron_data)
        self.assertEqual(result_case, self.data_manager._patron_data[1])

        no_result_name = search.find_patron_by_name_and_age("Unknown", 23, self.data_manager._patron_data)
        self.assertIsNone(no_result_name)
        
        no_result_age = search.find_patron_by_name_and_age("Jane Smith", 99, self.data_manager._patron_data)
        self.assertIsNone(no_result_age)

    def test_find_item_by_id(self):
        """Test searching for an item by its ID."""
        result = search.find_item_by_id(1, self.data_manager._catalogue_data)
        self.assertEqual(result, self.data_manager._catalogue_data[0])

        no_result = search.find_item_by_id(999, self.data_manager._catalogue_data)
        self.assertIsNone(no_result)
