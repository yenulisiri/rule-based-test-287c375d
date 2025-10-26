# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform basic arithmetic operations (addition, subtraction, multiplication, division).",
      "The system shall allow users to input numbers via a keyboard.",
      "The system shall allow users to input numbers via on-screen buttons.",
      "The system shall instantly display calculation results.",
      "The system shall include a clear function to reset inputs.",
      "The system shall support decimal numbers for calculations.",
      "The system shall include error handling to prevent invalid operations (e.g., division by zero).",
      "The system shall support keyboard shortcuts for faster interaction."
    ],
    "non_functional_requirements": [
      "The system shall be lightweight and efficient.",
      "The system shall provide a straightforward and intuitive user interface.",
      "The system shall perform quick calculations.",
      "The system shall ensure near-instantaneous calculations without lag (Performance).",
      "The user interface shall be simple and visually clear (Usability).",
      "The user interface shall be accessible to users of all levels (Usability).",
      "The system shall be compatible with Windows, macOS, and Linux operating systems (Compatibility).",
      "The system shall run efficiently without requiring extensive system resources (Resource Efficiency).",
      "The system shall handle large numbers and operations without unexpected crashes (Reliability).",
      "The system shall prevent unauthorized code execution (Security).",
      "The system shall allow for future enhancements (e.g., scientific calculations) without significant redesigns (Scalability).",
      "The software shall be lightweight and portable (Portability)."
    ],
    "constraints": [
      "The software must function on Windows, macOS, and Linux.",
      "The software must not require extensive system resources.",
      "The software's design must support future enhancements without significant redesign (Architectural constraint for scalability)."
    ],
    "uml_entities": [
      {
        "name": "CalculatorCore",
        "attributes": [
          "accumulator: double",
          "currentInput: String",
          "lastOperator: String"
        ],
        "methods": [
          "add(double value)",
          "subtract(double value)",
          "multiply(double value)",
          "divide(double value)",
          "clear()",
          "calculateResult()",
          "handleError(String type)"
        ]
      },
      {
        "name": "UserInterface",
        "attributes": [
          "displayContent: String"
        ],
        "methods": [
          "renderInput(String value)",
          "renderResult(String value)",
          "getKeyboardInput()",
          "getOnScreenButtonInput()"
        ]
      },
      {
        "name": "Display",
        "attributes": [
          "currentText: String"
        ],
        "methods": [
          "update(String text)"
        ]
      }
    ],
    "relationships": [
      {
        "from": "UserInterface",
        "to": "CalculatorCore",
        "type": "association",
        "label": "sends commands to"
      },
      {
        "from": "CalculatorCore",
        "to": "Display",
        "type": "association",
        "label": "sends results to"
      },
      {
        "from": "UserInterface",
        "to": "Display",
        "type": "association",
        "label": "manages"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "CalculationEngine",
          "type": "control"
        },
        {
          "name": "Display",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "inputNumber(2)"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculationEngine",
          "message": "processDigit(\"2\")"
        },
        {
          "order": 3,
          "from": "CalculationEngine",
          "to": "Display",
          "message": "update(\"2\")"
        },
        {
          "order": 4,
          "from": "User",
          "to": "CalculatorUI",
          "message": "inputOperator(\"+\")"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "CalculationEngine",
          "message": "setOperator(\"+\")"
        },
        {
          "order": 6,
          "from": "CalculationEngine",
          "to": "Display",
          "message": "update(\"2+\")"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "inputNumber(3)"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "CalculationEngine",
          "message": "processDigit(\"3\")"
        },
        {
          "order": 9,
          "from": "CalculationEngine",
          "to": "Display",
          "message": "update(\"2+3\")"
        },
        {
          "order": 10,
          "from": "User",
          "to": "CalculatorUI",
          "message": "pressEquals()"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "CalculationEngine",
          "message": "calculate()"
        },
        {
          "order": 12,
          "from": "CalculationEngine",
          "to": "CalculationEngine",
          "message": "performOperation()"
        },
        {
          "order": 13,
          "from": "CalculationEngine",
          "to": "Display",
          "message": "updateResult(\"5\")"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Simple Calculator Software",
        "use_cases": [
          {
            "name": "Perform Basic Calculation",
            "alias": "UC1"
          },
          {
            "name": "Clear Input",
            "alias": "UC2"
          },
          {
            "name": "Handle Decimal Input",
            "alias": "UC3"
          },
          {
            "name": "Handle Operation Error",
            "alias": "UC4"
          },
          {
            "name": "Use Keyboard Shortcuts",
            "alias": "UC5"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-287c375d/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-287c375d/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
