import pytest

from pydevkit.calculator import (
    add,
    calculate,
    divide,
    multiply,
    subtract,
)


def test_add():
    assert add(10, 20) == 30


def test_subtract():
    assert subtract(20, 10) == 10


def test_multiply():
    assert multiply(5, 4) == 20


def test_divide():
    assert divide(20, 5) == 4


def test_calculate():
    assert calculate("20+70") == 90
    assert calculate("50-20") == 30
    assert calculate("10*5") == 50
    assert calculate("100/4") == 25


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("20+5*3", 35),
        ("100/5+10", 30),
        ("50-10*2", 30),
        ("12 / 3 * 2", 8),
        ("10-3-2", 5),
        ("1.5 + .5 * 4 - 6 / 2", 0.5),
        ("-2 * 3 + 1e-2", -5.99),
    ],
)
def test_multiple_operations(expression, expected):
    assert calculate(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression", ["", "2", "1 2+3", "2+", "1*/3", "4+abc", "2**3", "1+2/0"])
def test_invalid_expressions(expression):
    with pytest.raises(ValueError):
        calculate(expression)
