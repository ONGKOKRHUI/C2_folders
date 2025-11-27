import unittest
from unittest.mock import patch
from src import user_input

class TestUserInput(unittest.TestCase):

    def test_is_int(self):
        """Test integer validation."""
        self.assertTrue(user_input.is_int("123"))
        self.assertTrue(user_input.is_int("-5"))
        self.assertFalse(user_input.is_int("abc"))
        self.assertFalse(user_input.is_int("1.5"))
        self.assertFalse(user_input.is_int(""))

    def test_is_float(self):
        """Test float validation."""
        self.assertTrue(user_input.is_float("123.45"))
        self.assertTrue(user_input.is_float("-0.5"))
        self.assertTrue(user_input.is_float("10"))
        self.assertFalse(user_input.is_float("abc"))
        self.assertFalse(user_input.is_float(""))

    @patch('builtins.input', return_value="hello world")
    def test_read_string(self, mock_input):
        """Test reading a string from input."""
        self.assertEqual(user_input.read_string("Prompt: "), "hello world")
        mock_input.assert_called_once_with("Prompt: ")

    @patch('builtins.input', side_effect=["abc", "1.5", "50"])
    def test_read_integer(self, mock_input):
        """Test reading an integer, handling invalid inputs first."""
        result = user_input.read_integer("Enter number: ")
        self.assertEqual(result, 50)
        self.assertEqual(mock_input.call_count, 3)

    @patch('builtins.input', side_effect=["abc", "10.5"])
    def test_read_float(self, mock_input):
        """Test reading a float, handling invalid inputs first."""
        result = user_input.read_float("Enter float: ")
        self.assertEqual(result, 10.5)
        self.assertEqual(mock_input.call_count, 2)

    @patch('builtins.input', side_effect=["0", "11", "5"])
    def test_read_integer_range(self, mock_input):
        """Test reading an integer within a specific range."""
        result = user_input.read_integer_range("Enter num (1-10): ", 1, 10)
        self.assertEqual(result, 5)
        self.assertEqual(mock_input.call_count, 3)

    @patch('builtins.input', side_effect=["-1.0", "100.1", "50.5"])
    def test_read_float_range(self, mock_input):
        """Test reading a float within a specific range."""
        result = user_input.read_float_range("Enter float (0-100): ", 0.0, 100.0)
        self.assertEqual(result, 50.5)
        self.assertEqual(mock_input.call_count, 3)

    @patch('builtins.input', side_effect=["maybe", "Y"])
    def test_read_bool_yes(self, mock_input):
        """Test reading a boolean 'yes' value."""
        result = user_input.read_bool("Confirm (y/n)? ")
        self.assertEqual(result, 'y')
        self.assertEqual(mock_input.call_count, 2)
    
    @patch('builtins.input', side_effect=["-", "n"])
    def test_read_bool_no(self, mock_input):
        """Test reading a boolean 'no' value."""
        result = user_input.read_bool("Confirm (y/n)? ")
        self.assertEqual(result, 'n')
        self.assertEqual(mock_input.call_count, 2)