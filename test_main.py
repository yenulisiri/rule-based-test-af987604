import unittest
from unittest.mock import patch, MagicMock
from io import StringIO

from main import Calculator, CalculatorUI  # Import actual classes from rule-based code

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_functionality(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_functionality(self):
        result = self.calculator.subtract(10, 4)
        self.assertEqual(result, 6)
        self.assertEqual(self.calculator.getResult(), 6)

    def test_multiply_functionality(self):
        result = self.calculator.multiply(6, 7)
        self.assertEqual(result, 42)
        self.assertEqual(self.calculator.getResult(), 42)

    def test_divide_functionality(self):
        result = self.calculator.divide(20, 5)
        self.assertEqual(result, 4)
        self.assertEqual(self.calculator.getResult(), 4)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_clear_functionality(self):
        self.calculator.add(5, 5)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0)

    def test_getResult_functionality(self):
        self.calculator.add(3, 7)
        self.assertEqual(self.calculator.getResult(), 10)
        self.calculator.subtract(5,2)
        self.assertEqual(self.calculator.getResult(),3)
        self.calculator.multiply(4,6)
        self.assertEqual(self.calculator.getResult(),24)
        self.calculator.divide(8,4)
        self.assertEqual(self.calculator.getResult(),2.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.ui = CalculatorUI()
        self.mock_input = patch('builtins.input', create=True)
        self.mock_print = patch('builtins.print', create=True)
        self.mock_stdout = patch('sys.stdout', new_callable=StringIO)

    def test_init(self):
        self.assertIsInstance(self.ui.calculator, Calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_addition(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("5.0 + 3.0 = 8.0")

    @patch('builtins.input', side_effect=['2', '10', '4', '6'])
    @patch('builtins.print')
    def test_start_subtraction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 - 4.0 = 6.0")

    @patch('builtins.input', side_effect=['3', '6', '7', '6'])
    @patch('builtins.print')
    def test_start_multiplication(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("6.0 * 7.0 = 42.0")

    @patch('builtins.input', side_effect=['4', '20', '5', '6'])
    @patch('builtins.print')
    def test_start_division(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("20.0 / 5.0 = 4.0")

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('builtins.print')
    def test_start_division_by_zero(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Error: Cannot divide by zero")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_start_clear(self, mock_print, mock_input):
        self.ui.calculator.add(5, 5)
        self.ui.start()
        mock_print.assert_any_call("Calculator cleared!")
        self.assertEqual(self.ui.calculator.getResult(), 0)

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_start_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Invalid choice! Please enter 1-6.")

    @patch('builtins.input', side_effect=['1', 'invalid', '5', '3', '6'])
    @patch('builtins.print')
    def test_getNumberInput_invalid_input(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Please enter a valid number!")

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_start_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_showMenu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Current result: 0")
        self.ui.calculator.add(5,3)

    def test_getNumberInput(self):
        with patch('builtins.input', return_value='10'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 10.0)

        with patch('builtins.input', side_effect=['invalid', '20']):
            with patch('builtins.print') as mock_print:
                result = self.ui.getNumberInput("Enter a number: ")
                self.assertEqual(result, 20.0)
                mock_print.assert_called_with("Please enter a valid number!")

if __name__ == '__main__':
    unittest.main()