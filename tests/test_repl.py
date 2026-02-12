"""Unit tests for calculator.repl — targeting 100% coverage."""

import pytest
from calculator.repl import display_menu, get_number, calculate, main, _get_symbol


# ---------------------------------------------------------------------------
# display_menu
# ---------------------------------------------------------------------------

def test_display_menu(capsys):
    """display_menu prints the operations menu."""
    result = display_menu()
    captured = capsys.readouterr()
    assert "Addition" in captured.out
    assert "Subtraction" in captured.out
    assert "Multiplication" in captured.out
    assert "Division" in captured.out
    assert "Quit" in captured.out
    assert "Addition" in result


# ---------------------------------------------------------------------------
# get_number
# ---------------------------------------------------------------------------

def test_get_number_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "42")
    assert get_number("Enter: ") == 42.0


def test_get_number_float(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3.14")
    assert get_number("Enter: ") == 3.14


def test_get_number_negative(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "-7")
    assert get_number("Enter: ") == -7.0


def test_get_number_invalid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "abc")
    with pytest.raises(ValueError, match="Invalid number"):
        get_number("Enter: ")


# ---------------------------------------------------------------------------
# calculate
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "choice, a, b, expected",
    [
        ("1", 2, 3, 5),
        ("2", 10, 4, 6),
        ("3", 3, 4, 12),
        ("4", 10, 2, 5.0),
    ],
    ids=["add", "subtract", "multiply", "divide"],
)
def test_calculate(choice, a, b, expected):
    assert calculate(choice, a, b) == expected


def test_calculate_invalid_choice():
    with pytest.raises(ValueError, match="Invalid choice"):
        calculate("9", 1, 2)


def test_calculate_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculate("4", 1, 0)


# ---------------------------------------------------------------------------
# _get_symbol
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "choice, symbol",
    [("1", "+"), ("2", "-"), ("3", "*"), ("4", "/")],
)
def test_get_symbol(choice, symbol):
    assert _get_symbol(choice) == symbol


def test_get_symbol_unknown():
    assert _get_symbol("9") == "?"


# ---------------------------------------------------------------------------
# main — REPL integration tests
# ---------------------------------------------------------------------------

def test_main_quit(monkeypatch, capsys):
    """User selects quit immediately."""
    inputs = iter(["5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    main()
    out = capsys.readouterr().out
    assert "Goodbye" in out


def test_main_addition(monkeypatch, capsys):
    """User performs one addition then quits."""
    inputs = iter(["1", "3", "4", "5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    main()
    out = capsys.readouterr().out
    assert "7" in out
    assert "Goodbye" in out


def test_main_division_by_zero(monkeypatch, capsys):
    """Division by zero is handled gracefully."""
    inputs = iter(["4", "10", "0", "5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    main()
    out = capsys.readouterr().out
    assert "Cannot divide by zero" in out


def test_main_invalid_choice(monkeypatch, capsys):
    """Invalid menu choice is handled gracefully."""
    inputs = iter(["9", "5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    main()
    out = capsys.readouterr().out
    assert "Invalid choice" in out


def test_main_invalid_number(monkeypatch, capsys):
    """Non-numeric input is handled gracefully."""
    inputs = iter(["1", "abc", "5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    main()
    out = capsys.readouterr().out
    assert "Invalid number" in out
