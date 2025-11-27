import unittest
from unittest.mock import patch
from src.bat_ui import BatUI
from src.data_mgmt import DataManager
from src.patron import Patron
#from src.patron import Patron
#from src.borrowable_item import BorrowableItem
#from src.loan import Loan
#from datetime import datetime
#import src.config as config

class TestBatUI(unittest.TestCase):

    def setUp(self):
        """
        Set up a mock DataManager with pre-populated data and a BatUI instance for each test.
        This ensures tests are isolated and have a consistent state to run against.
        """
        self.data_manager = DataManager()
        # Creating mock patrons for testing and isolation
        # Patron 1: Has outstanding fees and an active loan.
        self.patron1 = Patron()
        self.patron1._id = 101

        # Patron 2: No fees, no loans, fully trained.
        self.patron2 = Patron()
        self.patron2._id = 102

        self.data_manager._patron_data = [self.patron1,self.patron2]
        
        # Create a new BatUI instance for each test
        self.ui = BatUI(self.data_manager)

    """
    Testing the Main Menu
    """

    @patch("builtins.input", side_effect=["1"])
    def test_main_menu_1_loan_item(self, mock_input):
        """Test that the loan item menu is selected when 1 is entered."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM")
    
    @patch("builtins.input", side_effect=["2"])
    def test_main_menu_2_return_item(self, mock_input):
        """Test that the return item menu is selected when 2 is entered."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "RETURN ITEM")
    
    @patch("builtins.input", side_effect=["3"])
    def test_main_menu_3_search_for_patron(self, mock_input):
        """Test that the search for patron menu is selected when 3 is entered."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON")
    
    @patch("builtins.input", side_effect=["4"])
    def test_main_menu_4_register_patron(self, mock_input):
        """Test that the register patron menu is selected when 4 is entered."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "REGISTER PATRON")
    
    @patch("builtins.input", side_effect=["5"])
    def test_main_menu_5_access_makerspace(self, mock_input):
        """Test that the access makerspace menu is selected when 5 is entered."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "ACCESS MAKERSPACE")
    
    @patch("builtins.input", side_effect=["6"])
    def test_main_menu_6_quit(self, mock_input):
        """Test that the quit menu is selected when 6 is entered."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "QUIT")
    
    @patch("builtins.input", side_effect=["7", "1"])
    def test_main_menu_invalid_then_valid(self, mock_input):
        """
        Verify the user is prompted again until a valid input is given.
        The internal user_input.read_integer_range handles the loop, consuming
        all provided side_effects until a valid one is found.
        """
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM")

    """
    Testing Loan Items method
    """

    @patch("builtins.input", side_effect=["1", "y", "Jane Smith", "23", "10"])
    def test_loan_item_success(self, mock_input):
        """Test successfully loaning an item to an eligible patron."""
        next_screen_func = self.ui._loan_item()
        self.assertEqual(next_screen_func, self.ui._main_menu)

    @patch("builtins.input", side_effect=["999"])
    def test_loan_item_fail_item_not_found(self, mock_input):
        """Test loaning an item fails if the item ID does not exist."""
        next_screen_func = self.ui._loan_item()
        self.assertEqual(next_screen_func, self.ui._main_menu)

    @patch("builtins.input", side_effect=["1", "y", "Unknown Person", "99"])
    def test_loan_item_fail_patron_not_found(self, mock_input):
        """Test loaning an item fails if the patron is not found."""
        next_screen_func = self.ui._loan_item()
        self.assertEqual(next_screen_func, self.ui._main_menu)

    @patch("builtins.input", side_effect=["1", "n"])
    def test_loan_item_user_cancels(self, mock_input):
        """Test the user cancelling the loan after confirming the item."""
        next_screen_func = self.ui._loan_item()
        self.assertEqual(next_screen_func, self.ui._main_menu)

    @patch("builtins.input", side_effect=["2", "y", "John Doe", "95", "10"]) # refer to patrons.json first person
    def test_loan_item_fail_business_logic(self, mock_input):
        """Test loan failure when patron is ineligible (e.g., outstanding fees)."""
        next_screen_func = self.ui._loan_item()
        self.assertEqual(next_screen_func, self.ui._main_menu)


    """
    Testing Return Items method
    """

    @patch("builtins.input", side_effect=["John Doe", "95", "2"]) # refer to patrons.json first person
    def test_return_item_success(self, mock_input):
        """Test the successful return of an item."""
        next_screen_func = self.ui._return_item()
        self.assertEqual(next_screen_func, self.ui._main_menu)

    @patch("builtins.input", side_effect=["Unknown Person", "99"])
    def test_return_item_patron_not_found(self, mock_input):
        """Test returning an item fails if the patron is not found."""
        next_screen_func = self.ui._return_item()
        self.assertEqual(next_screen_func, self.ui._main_menu)

    @patch("builtins.input", side_effect=["John Doe", "95", "999", "2"])
    def test_return_item_invalid_then_valid_id(self, mock_input):
        """Test the loop for entering an item ID to return."""
        next_screen_func = self.ui._return_item()
        self.assertEqual(next_screen_func, self.ui._main_menu)

    """
    Testing Search for Patron method
    """

    @patch("builtins.input", side_effect=["1", "John Doe"])
    def test_search_for_patron_by_name_found(self, mock_input):
        """
        Test searching for a patron by name who exists.
        The screen should loop back to itself after a search.
        """
        next_screen_func = self.ui._search_for_patron()
        self.assertEqual(next_screen_func, self.ui._search_for_patron)

    @patch("builtins.input", side_effect=["1", "Unknown Person"])
    def test_search_for_patron_by_name_not_found(self, mock_input):
        """
        Test searching for a patron by name who does not exist.
        The screen should loop back to itself after a search.
        """
        next_screen_func = self.ui._search_for_patron()
        self.assertEqual(next_screen_func, self.ui._search_for_patron)

    @patch("builtins.input", side_effect=["2", "30"])
    def test_search_for_patron_by_age_found(self, mock_input):
        """
        Test searching for a patron by age who exists.
        The screen should loop back to itself after a search.
        """
        next_screen_func = self.ui._search_for_patron()
        self.assertEqual(next_screen_func, self.ui._search_for_patron)

    @patch("builtins.input", side_effect=["2", "99"])
    def test_search_for_patron_by_age_not_found(self, mock_input):
        """
        Test searching for a patron by age who does not exist.
        The screen should loop back to itself after a search.
        """
        next_screen_func = self.ui._search_for_patron()
        self.assertEqual(next_screen_func, self.ui._search_for_patron)

    @patch("builtins.input", side_effect=["3"])
    def test_search_for_patron_back_to_main(self, mock_input):
        """Test choosing to go back to the main menu from the search screen."""
        next_screen_func = self.ui._search_for_patron()
        self.assertEqual(next_screen_func, self.ui._main_menu)
    
    """
    Testing Register Patron method
    """
    @patch("builtins.input", side_effect=["New Person", "45"])
    def test_register_patron_success(self, mock_input):
        """Test successfully registering a new patron."""
        initial_patron_count = len(self.data_manager._patron_data)
        next_screen_func = self.ui._register_patron()
        self.assertEqual(next_screen_func, self.ui._main_menu)
        
        # Verify a new patron was added
        self.assertEqual(len(self.data_manager._patron_data), initial_patron_count + 1)
        new_patron = self.data_manager._patron_data[-1]
        self.assertEqual(new_patron._name, "New Person")
        self.assertEqual(new_patron._age, 45)

    """
    Testing Access Makerspace method
    """

    @patch("builtins.input", side_effect=["Jane Smith", "23"])
    def test_access_makerspace_allowed(self, mock_input):
        """Test makerspace access for a patron who is allowed."""
        next_screen_func = self.ui._access_makerspace()
        self.assertEqual(next_screen_func, self.ui._main_menu)

    @patch("builtins.input", side_effect=["John Doe", "30"])
    def test_access_makerspace_not_allowed(self, mock_input):
        """Test makerspace access for a patron who is not allowed (e.g., no training)."""
        next_screen_func = self.ui._access_makerspace()
        self.assertEqual(next_screen_func, self.ui._main_menu)

    @patch("builtins.input", side_effect=["Unknown Person", "99"])
    def test_access_makerspace_patron_not_found(self, mock_input):
        """Test makerspace access for a non-existent patron."""
        next_screen_func = self.ui._access_makerspace()
        self.assertEqual(next_screen_func, self.ui._main_menu)

    # --- Quit Tests ---

    @patch("src.data_mgmt.DataManager.save_patrons")
    @patch("src.data_mgmt.DataManager.save_catalogue")
    def test_quit_saves_data(self, mock_save_catalogue, mock_save_patrons):
        """Test that the quit screen calls the data saving methods."""
        next_screen_func = self.ui._quit()
        
        # Verify that the save methods were called exactly once
        mock_save_patrons.assert_called_once()
        mock_save_catalogue.assert_called_once()
        
        # Verify it remains on the quit screen
        self.assertEqual(next_screen_func, self.ui._quit)