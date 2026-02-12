"""Unit tests for calculator.operations with parameterized tests."""

import pytest
from calculator.operations import add, subtract, multiply, divide


# ---------------------------------------------------------------------------
# Parameterized tests – cover many input scenarios efficiently
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (-1, -1, -2),
        (-1, 3, 2),
        (0, 0, 0),
        (1.5, 2.5, 4.0),
        (100, -100, 0),
    ],
    ids=[
        "positive+positive",
        "negative+negative",
        "negative+positive",
        "zero+zero",
        "float+float",
        "large_opposite",
    ],
)
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 4, 6),
        (3, 7, -4),
        (0, 0, 0),
        (-5, -3, -2),
        (2.5, 1.5, 1.0),
    ],
    ids=[
        "basic",
        "negative_result",
        "zero-zero",
        "negative-negative",
        "float-float",
    ],
)
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (3, 4, 12),
        (5, 0, 0),
        (-2, 3, -6),
        (-3, -4, 12),
        (1.5, 2, 3.0),
    ],
    ids=[
        "positive*positive",
        "by_zero",
        "negative*positive",
        "negative*negative",
        "float*int",
    ],
)
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5.0),
        (7, 2, 3.5),
        (-6, 3, -2.0),
        (-6, -3, 2.0),
        (0, 5, 0.0),
    ],
    ids=[
        "even_division",
        "float_result",
        "negative_dividend",
        "both_negative",
        "zero_dividend",
    ],
)
def test_divide(a, b, expected):
    assert divide(a, b) == expected


def test_divide_by_zero():
    """Division by zero must raise ValueError with a clear message."""
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(1, 0)
