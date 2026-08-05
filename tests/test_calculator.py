import sys
import os

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from calculator import add, subtract, multiply, divide, is_prime, factorial


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(-2, -3) == -5


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (0, 0, 0),
        (1000000, 2000000, 3000000),
        (2.5, 0.5, 3.0),
        (-2.5, 2.5, 0.0),
    ],
)
def test_add_parametrized(a, b, expected):
    assert add(a, b) == expected


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(3, 5) == -2
    assert subtract(0, 0) == 0


def test_subtract_negative_result():
    assert subtract(-5, -10) == 5
    assert subtract(1.5, 2.0) == -0.5


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 3) == -6
    assert multiply(0, 5) == 0


def test_multiply_negatives_cancel_out():
    assert multiply(-3, -4) == 12
    assert multiply(2.5, 4) == 10.0


def test_divide():
    assert divide(10, 2) == 5
    assert divide(7, 2) == 3.5


def test_divide_negative_numbers():
    assert divide(-10, 2) == -5
    assert divide(10, -2) == -5
    assert divide(-10, -2) == 5


def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        divide(10, 0)


def test_divide_zero_by_zero_raises():
    with pytest.raises(ValueError):
        divide(0, 0)


def test_divide_zero_numerator():
    assert divide(0, 5) == 0


@pytest.mark.parametrize(
    "n, expected",
    [
        (1, False),
        (2, True),
        (3, True),
        (4, False),
        (17, True),
        (18, False),
        (0, False),
        (-5, False),
    ],
)
def test_is_prime(n, expected):
    assert is_prime(n) == expected


def test_is_prime_larger_numbers():
    assert is_prime(97) is True
    assert is_prime(100) is False
    assert is_prime(101) is True


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120


def test_factorial_larger_number():
    assert factorial(10) == 3628800


def test_factorial_negative_raises():
    with pytest.raises(ValueError):
        factorial(-1)
    with pytest.raises(ValueError):
        factorial(-100)
