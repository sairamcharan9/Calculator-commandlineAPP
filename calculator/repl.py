"""REPL (Read-Eval-Print Loop) interface for the calculator."""

from calculator.operations import add, subtract, multiply, divide

OPERATIONS = {
    "1": ("Addition", add),
    "2": ("Subtraction", subtract),
    "3": ("Multiplication", multiply),
    "4": ("Division", divide),
}


def display_menu() -> str:
    """Print the operations menu and return formatted string."""
    menu = (
        "\nPlease select an operation:\n"
        "  1. Addition (+)\n"
        "  2. Subtraction (-)\n"
        "  3. Multiplication (*)\n"
        "  4. Division (/)\n"
        "  5. Quit\n"
    )
    print(menu)
    return menu


def get_number(prompt: str) -> float:
    """Prompt the user for a number and validate the input.

    Args:
        prompt: The message displayed to the user.

    Returns:
        The validated number as a float.

    Raises:
        ValueError: If the input cannot be converted to a float.
    """
    raw = input(prompt).strip()
    try:
        return float(raw)
    except ValueError:
        raise ValueError(f"Invalid number: '{raw}'. Please enter a valid number.")


def calculate(choice: str, a: float, b: float) -> float:
    """Perform the chosen arithmetic operation.

    Args:
        choice: The menu choice ('1'–'4').
        a: First operand.
        b: Second operand.

    Returns:
        The result of the operation.

    Raises:
        ValueError: If the choice is invalid or division by zero occurs.
    """
    if choice not in OPERATIONS:
        raise ValueError(f"Invalid choice: '{choice}'. Please select 1–4.")
    _, operation = OPERATIONS[choice]
    return operation(a, b)


def main() -> None:
    """Run the interactive calculator REPL."""
    print("=" * 40)
    print("   Welcome to the Calculator App!")
    print("=" * 40)

    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "5":
            print("\nThank you for using the Calculator. Goodbye!")
            break

        if choice not in OPERATIONS:
            print(f"\nError: Invalid choice '{choice}'. Please select 1–5.")
            continue

        operation_name, _ = OPERATIONS[choice]

        try:
            a = get_number(f"Enter the first number: ")
            b = get_number(f"Enter the second number: ")
        except ValueError as err:
            print(f"\nError: {err}")
            continue

        try:
            result = calculate(choice, a, b)
            print(f"\n  {a} {_get_symbol(choice)} {b} = {result}")
        except ValueError as err:
            print(f"\nError: {err}")


def _get_symbol(choice: str) -> str:
    """Return the arithmetic symbol for a menu choice."""
    symbols = {"1": "+", "2": "-", "3": "*", "4": "/"}
    return symbols.get(choice, "?")
