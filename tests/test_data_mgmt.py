import unittest
from src.data_mgmt import DataManager
from src.borrowable_item import BorrowableItem
import src.config as config
import json

class TestDataMgmtClass(unittest.TestCase):

    def setUp(self):
        """
        Initialise data manager for each test case
        """
        self.data_manager = DataManager()


    #test register patron is tested in test_bat_ui

    def test_load_patrons(self):
        """
        Test the load_patrons method.
        this test if patron data is correctly loaded
        """
        self.assertEqual(len(self.data_manager._patron_data), 100)

    def test_load_catalogue(self):
        """
        Test the load_catalogue method.
        this test if catalogue data is correctly loaded
        """
        self.assertEqual(len(self.data_manager._catalogue_data), 7)
    
    def test_save_catalogue(self):
        """
        Test the save_catalogue method.
        this test if catalogue data is correctly saved
        """
        #temporary test file for testing
        config.CATALOGUE_DATA = "temp_catalogue_data.json"

        borrowable_item = BorrowableItem()
        borrowable_item.load_data({
            "item_id": 110,
            "item_name": "Dumbell",
            "item_type": "GYMSS",
            "year": 2004,
            "number_owned": 2,
            "on_loan": 0,
        })

        self.data_manager._catalogue_data = [borrowable_item]

        self.data_manager.save_catalogue()

        #checking if the item is saved
        with open("temp_catalogue_data.json", 'r') as saved_catalogue_file:
            saved_catalogue_data = json.load(saved_catalogue_file)

        self.assertEqual(saved_catalogue_data[0]["item_id"], 110)
        #restores the original file path
        config.CATALOGUE_DATA = "data/catalogue.json"


    def test_save_patrons(self):
        """
        Test the save_patrons method.
        this test if patron data is correctly saved
        """
        config.PATRON_DATA = "temp_patron_data.json"

        self.data_manager.register_patron("John Smith", 23)
        self.data_manager.save_patrons()

        with open("temp_patron_data.json", 'r') as saved_patron_file:
            saved_patrons_data = json.load(saved_patron_file)

        self.assertEqual(len(saved_patrons_data), 101) #check if the person added

        config.PATRON_DATA = "data/patrons.json"
    
    def test_load_catalogue_error(self):
        """
        Test the load_catalogue method for error handling.
        Ensures that SystemExit is raised if the catalogue file is invalid.
        """
        config.CATALOGUE_DATA = "invalid_catalogue.json"

        with self.assertRaises(SystemExit):
            self.data_manager.load_catalogue()

        config.CATALOGUE_DATA = "data/catalogue.json"

    def test_load_patrons_error(self):
        """
        Test the load_patrons method for error handling.
        Ensures that SystemExit is raised if the patrons file is invalid.
        """
        config.PATRON_DATA = "invalid_patrons.json"

        with self.assertRaises(SystemExit):
            self.data_manager.load_patrons()

        config.PATRON_DATA = "data/patrons.json"
    