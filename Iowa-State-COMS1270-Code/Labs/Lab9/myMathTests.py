"""
myMathTests.py

Author: Ceylin Telli
Date: July 28, 2025
Lab #9 

This file contains unit tests for all functions in the myMath.py module.
"""

import pytest
from myMath import (
    add, subtract, multiply, divide, power, factorial, is_prime, sum_of_digits,
    gcd, fib, lcm, square_root, abs_diff, log, mod, mean, median, mode,
    celsius_to_fahrenheit, fahrenheit_to_celsius, inverse, triangular_number
)


def test_add():
    assert add(1, 2) == 3
    assert add(-1, -1) == -2
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(3, 5) == -2


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-1, 5) == -5


def test_divide():
    assert divide(10, 2) == 5
    assert divide(9, 3) == 3
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1


def test_factorial():
    assert factorial(0) == 1
    assert factorial(5) == 120
    with pytest.raises(ValueError):
        factorial(-3)


def test_is_prime():
    assert is_prime(2)
    assert is_prime(7)
    assert not is_prime(1)
    assert not is_prime(9)


def test_sum_of_digits():
    assert sum_of_digits(123) == 6
    assert sum_of_digits(0) == 0


def test_gcd():
    assert gcd(12, 15) == 3
    assert gcd(7, 1) == 1


def test_fib():
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(6) == 8


def test_lcm():
    assert lcm(4, 6) == 12
    assert lcm(7, 3) == 21


def test_square_root():
    assert square_root(9) == 3
    assert square_root(0) == 0


def test_abs_diff():
    assert abs_diff(10, 5) == 5
    assert abs_diff(3, 8) == 5


def test_log():
    assert log(100, 10) == 2
    with pytest.raises(ValueError):
        log(-1)


def test_mod():
    assert mod(10, 3) == 1
    assert mod(7, 7) == 0


def test_mean():
    assert mean([1, 2, 3]) == 2
    assert mean([5]) == 5


def test_median():
    assert median([1, 3, 2]) == 2
    assert median([1, 2, 3, 4]) == 2.5


def test_mode():
    assert mode([1, 2, 2, 3]) == 2
    assert mode([4, 4, 1, 1, 4]) == 4


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212


def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == 100


def test_inverse():
    assert inverse(2) == 0.5
    with pytest.raises(ZeroDivisionError):
        inverse(0)


def test_triangular_number():
    assert triangular_number(1) == 1
    assert triangular_number(5) == 15
