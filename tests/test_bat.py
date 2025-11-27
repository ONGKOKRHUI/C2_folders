import unittest
from unittest.mock import patch
from src.bat import Bat

class TestBat(unittest.TestCase):

    @patch('src.bat.DataManager')
    @patch('src.bat.BatUI')
    def test_run_loop(self, mock_bat_ui, mock_data_manager):
        """Test the main application run loop."""
        
        # Configure the mock UI to control the loop
        mock_ui_instance = mock_bat_ui.return_value
        # Simulate the UI flow: MAIN MENU -> some other screen -> QUIT
        mock_ui_instance.get_current_screen.side_effect = ["MAIN MENU", "LOAN ITEM", "QUIT"]

        bat_app = Bat()
        bat_app.run()
        
        # Verify that DataManager and BatUI were initialized
        mock_data_manager.assert_called_once()
        mock_bat_ui.assert_called_once_with(mock_data_manager.return_value)
        
        # The loop runs for "MAIN MENU" and "LOAN ITEM". It stops when get_current_screen is "QUIT".
        # Then, run_current_screen is called one last time for the quit screen itself.
        # Total calls = 2 (in loop) + 1 (post loop) = 3
        self.assertEqual(mock_ui_instance.run_current_screen.call_count, 3)