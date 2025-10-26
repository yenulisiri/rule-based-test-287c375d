import unittest
from unittest.mock import patch, MagicMock
from main import CalculatorCore, Display, UserInterface
import math

class TestCalculatorCore(unittest.TestCase):
    def setUp(self):
        self.calculator = CalculatorCore()

    def test_add(self):
        self.calculator.add(5.0)
        self.assertEqual(self.calculator.accumulator, 5.0)
        self.assertEqual(self.calculator.lastOperator, "+")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_subtract(self):
        self.calculator.subtract(10.0)
        self.assertEqual(self.calculator.accumulator, 10.0)
        self.assertEqual(self.calculator.lastOperator, "-")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_multiply(self):
        self.calculator.multiply(2.5)
        self.assertEqual(self.calculator.accumulator, 2.5)
        self.assertEqual(self.calculator.lastOperator, "*")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_divide(self):
        self.calculator.divide(20.0)
        self.assertEqual(self.calculator.accumulator, 20.0)
        self.assertEqual(self.calculator.lastOperator, "/")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_clear(self):
        self.calculator.accumulator = 10.0
        self.calculator.currentInput = "5"
        self.calculator.lastOperator = "+"
        self.calculator.awaiting_new_operand = False
        self.calculator.clear()
        self.assertEqual(self.calculator.accumulator, 0.0)
        self.assertEqual(self.calculator.currentInput, "0")
        self.assertEqual(self.calculator.lastOperator, "")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_calculate_result_no_operator(self):
        self.calculator.currentInput = "15"
        result = self.calculator.calculateResult()
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.accumulator, 15.0)
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_calculate_result_addition(self):
        self.calculator.accumulator = 5.0
        self.calculator.currentInput = "10"
        self.calculator.lastOperator = "+"
        result = self.calculator.calculateResult()
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.currentInput, "15.0")
        self.assertEqual(self.calculator.lastOperator, "")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_calculate_result_subtraction(self):
        self.calculator.accumulator = 20.0
        self.calculator.currentInput = "5"
        self.calculator.lastOperator = "-"
        result = self.calculator.calculateResult()
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.currentInput, "15.0")
        self.assertEqual(self.calculator.lastOperator, "")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_calculate_result_multiplication(self):
        self.calculator.accumulator = 3.0
        self.calculator.currentInput = "7"
        self.calculator.lastOperator = "*"
        result = self.calculator.calculateResult()
        self.assertEqual(result, 21.0)
        self.assertEqual(self.calculator.currentInput, "21.0")
        self.assertEqual(self.calculator.lastOperator, "")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_calculate_result_division(self):
        self.calculator.accumulator = 100.0
        self.calculator.currentInput = "4"
        self.calculator.lastOperator = "/"
        result = self.calculator.calculateResult()
        self.assertEqual(result, 25.0)
        self.assertEqual(self.calculator.currentInput, "25.0")
        self.assertEqual(self.calculator.lastOperator, "")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_calculate_result_division_by_zero(self):
        self.calculator.accumulator = 10.0
        self.calculator.currentInput = "0"
        self.calculator.lastOperator = "/"
        result = self.calculator.calculateResult()
        self.assertTrue(math.isnan(result))
        self.assertEqual(self.calculator.currentInput, "Error")
        self.assertEqual(self.calculator.accumulator, 0.0)
        self.assertEqual(self.calculator.lastOperator, "")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_calculate_result_invalid_input(self):
        self.calculator.currentInput = "abc"
        result = self.calculator.calculateResult()
        self.assertTrue(math.isnan(result))
        self.assertEqual(self.calculator.currentInput, "Error")
        self.assertEqual(self.calculator.accumulator, 0.0)
        self.assertEqual(self.calculator.lastOperator, "")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_handle_error_division_by_zero(self):
        self.calculator.handleError("DivisionByZero")
        self.assertEqual(self.calculator.currentInput, "Error")
        self.assertEqual(self.calculator.accumulator, 0.0)
        self.assertEqual(self.calculator.lastOperator, "")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_handle_error_invalid_input(self):
        self.calculator.handleError("InvalidInput")
        self.assertEqual(self.calculator.currentInput, "Error")
        self.assertEqual(self.calculator.accumulator, 0.0)
        self.assertEqual(self.calculator.lastOperator, "")
        self.assertTrue(self.calculator.awaiting_new_operand)

    def test_calculate_result_currentInput_is_Error(self):
        self.calculator.accumulator = 5.0
        self.calculator.currentInput = "Error"
        self.calculator.lastOperator = "+"
        result = self.calculator.calculateResult()
        self.assertEqual(result, 5.0)  # Accumulator should remain unchanged
        self.assertEqual(self.calculator.currentInput, "5.0")
        self.assertEqual(self.calculator.lastOperator, "")
        self.assertTrue(self.calculator.awaiting_new_operand)

class TestDisplay(unittest.TestCase):
    def setUp(self):
        self.display = Display()

    def test_update(self):
        self.display.update("42")
        self.assertEqual(self.display.currentText, "42")

class TestUserInterface(unittest.TestCase):
    def setUp(self):
        self.ui = UserInterface()

    def test_render_input_initial_zero(self):
        self.ui.displayContent = "0"
        self.ui.renderInput("5")
        self.assertEqual(self.ui.displayContent, "5")

    def test_render_input_error_state(self):
        self.ui.displayContent = "Error"
        self.ui.renderInput("1")
        self.assertEqual(self.ui.displayContent, "1")

    def test_render_input_operator(self):
        self.ui.displayContent = "123"
        self.ui.renderInput("+")
        self.assertEqual(self.ui.displayContent, "+")

    def test_render_input_decimal_point(self):
        self.ui.displayContent = "5"
        self.ui.renderInput(".")
        self.assertEqual(self.ui.displayContent, "5.")

    def test_render_input_multiple_decimal_points(self):
        self.ui.displayContent = "5."
        self.ui.renderInput(".")
        self.assertEqual(self.ui.displayContent, "5.")

    def test_render_input_normal_digit_append(self):
        self.ui.displayContent = "12"
        self.ui.renderInput("3")
        self.assertEqual(self.ui.displayContent, "123")

    def test_render_result(self):
        self.ui.renderResult("25.0")
        self.assertEqual(self.ui.displayContent, "25.0")

    @patch('main.UserInterface.getKeyboardInput', return_value="")
    def test_get_keyboard_input(self, mock_getKeyboardInput):
        self.ui.getKeyboardInput()
        mock_getKeyboardInput.assert_called_once()

    @patch('main.UserInterface.getOnScreenButtonInput', return_value="")
    def test_get_on_screen_button_input(self, mock_getOnScreenButtonInput):
        self.ui.getOnScreenButtonInput()
        mock_getOnScreenButtonInput.assert_called_once()

if __name__ == '__main__':
    unittest.main()