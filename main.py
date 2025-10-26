class CalculatorCore:
    def __init__(self, accumulator: double=None, currentInput: str="", lastOperator: str="", sends results to 1=None):
        self.accumulator = accumulator
        self.currentInput = currentInput
        self.lastOperator = lastOperator
        self.sends results to 1 = sends results to 1
    def add(self, value: double) -> None:
        if self.lastOperator:
            self.calculateResult()
        self.accumulator = value
        self.lastOperator = "+"
        self.awaiting_new_operand = True # Next digit input should clear the display/currentInput
        print(f"Operator '+' set. Stored value: {self.accumulator}")
    def subtract(self, value: double) -> None:
        if self.lastOperator:
            self.calculateResult()
        self.accumulator = value
        self.lastOperator = "-"
        self.awaiting_new_operand = True
        print(f"Operator '-' set. Stored value: {self.accumulator}")
    def multiply(self, value: double) -> None:
        if self.lastOperator:
            self.calculateResult()
        self.accumulator = value
        self.lastOperator = "*"
        self.awaiting_new_operand = True
        print(f"Operator '*' set. Stored value: {self.accumulator}")
    def divide(self, value: double) -> None:
        if self.lastOperator:
            self.calculateResult()
        self.accumulator = value
        self.lastOperator = "/"
        self.awaiting_new_operand = True
        print(f"Operator '/' set. Stored value: {self.accumulator}")
    def clear(self) -> None:
        self.accumulator = 0.0
        self.currentInput = "0"
        self.lastOperator = ""
        self.awaiting_new_operand = True
        print("Calculator cleared. All values reset.")
    def calculateResult(self) -> double:
        if not self.lastOperator:
            try:
                self.accumulator = float(self.currentInput) if self.currentInput and self.currentInput != "Error" else self.accumulator
            except ValueError:
                self.handleError("InvalidInput")
                return float('nan') # Not a Number
            self.awaiting_new_operand = True
            print(f"No pending operator. Result is current input/accumulator: {self.accumulator}")
            return self.accumulator
        current_val_operand = 0.0
        try:
            current_val_operand = float(self.currentInput) if self.currentInput and self.currentInput != "Error" else 0.0
        except ValueError:
            self.handleError("InvalidInput")
            return float('nan')
        if self.lastOperator == "+":
            self.accumulator += current_val_operand
        elif self.lastOperator == "-":
            self.accumulator -= current_val_operand
        elif self.lastOperator == "*":
            self.accumulator *= current_val_operand
        elif self.lastOperator == "/":
            if current_val_operand == 0:
                self.handleError("DivisionByZero")
                return float('nan') # Return NaN for division by zero error
            self.accumulator /= current_val_operand
        self.currentInput = str(self.accumulator)
        self.lastOperator = ""
        self.awaiting_new_operand = True
        print(f"Calculated result: {self.accumulator}")
        return self.accumulator
    def handleError(self, type: str) -> None:
        if type == "DivisionByZero":
            print("Error: Division by zero is not allowed.")
            self.currentInput = "Error"
            self.accumulator = 0.0
            self.lastOperator = ""
            self.awaiting_new_operand = True
        elif type == "InvalidInput":
            print("Error: Invalid input provided (e.g., non-numeric).")
            self.currentInput = "Error"
            self.accumulator = 0.0
            self.lastOperator = ""
            self.awaiting_new_operand = True
        else:
            print(f"An unknown error occurred: {type}")

class Display:
    def __init__(self, currentText: str=""):
        self.currentText = currentText
    def update(self, text: str) -> None:
        self.currentText = text
        print(f"Display updated to: {self.currentText}")

class UserInterface:
    def __init__(self, displayContent: str="", sends commands to 1=None, manages 1=None):
        self.displayContent = displayContent
        self.sends commands to 1 = sends commands to 1
        self.manages 1 = manages 1
    def renderInput(self, value: str) -> None:
        if self.displayContent == "0" or self.displayContent == "Error" or \
           (len(value) == 1 and not value.isdigit() and value != "."): # If operator, replace
            self.displayContent = value
        elif value == "." and "." in self.displayContent:
            pass
        else:
            self.displayContent += value
        print(f"Displaying input: {self.displayContent}")
    def renderResult(self, value: str) -> None:
        self.displayContent = value
        print(f"Displaying result: {self.displayContent}")
    def getKeyboardInput(self) -> str:
        print("Simulating keyboard input. (This method would capture actual keyboard presses.)")
        return "" 
    def getOnScreenButtonInput(self) -> str:
        print("Simulating on-screen button input. (This method would capture actual button clicks.)")
        return ""

if __name__ == "__main__":
    display = Display()
    try:
        calculator_core = CalculatorCore(display)
    except TypeError:
        calculator_core = CalculatorCore()
    if hasattr(calculator_core, 'display') and getattr(calculator_core, 'display', None) is None:
        setattr(calculator_core, 'display', display)
    if hasattr(calculator_core, 'start') and callable(getattr(calculator_core, 'start')):
        calculator_core.start()

