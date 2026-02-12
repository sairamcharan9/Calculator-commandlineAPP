# Calculator Command-Line App

A command-line calculator with an interactive REPL interface, built in Python.

## Project Structure

```
├── calculator/                 # Application package
│   ├── __init__.py
│   ├── operations.py           # Core arithmetic (add, subtract, multiply, divide)
│   └── repl.py                 # REPL interface with menu-driven prompts
├── tests/                      # Test suite (pytest)
│   ├── __init__.py
│   ├── test_operations.py      # Parameterized tests for operations
│   └── test_repl.py            # Tests for REPL, input validation, error handling
├── .github/workflows/ci.yml    # GitHub Actions CI (tests + 100 % coverage gate)
├── main.py                     # Entry point
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

```bash
# 1. Clone the repository
git clone git@github.com:sairamcharan9/Calculator-commandlineAPP.git
cd Calculator-commandlineAPP

# 2. Create and activate a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

You will see a menu like this:

```
========================================
   Welcome to the Calculator App!
========================================

Please select an operation:
  1. Addition (+)
  2. Subtraction (-)
  3. Multiplication (*)
  4. Division (/)
  5. Quit

Enter your choice (1-5):
```

Select an operation, enter two numbers, and the result will be displayed.
Type **5** to quit.

## Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage report
pytest --cov=calculator --cov-report=term-missing

# Enforce 100 % coverage (same as CI)
pytest --cov=calculator --cov-report=term-missing --cov-fail-under=100
```

## Continuous Integration

GitHub Actions automatically runs on every push and pull request:

- **Runs the full test suite** with `pytest`  
- **Enforces 100 % code coverage** — the build fails if any line is untested

See [`.github/workflows/ci.yml`](.github/workflows/ci.yml) for the workflow configuration.
