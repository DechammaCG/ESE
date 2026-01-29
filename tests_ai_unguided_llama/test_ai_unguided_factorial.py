import pytest
from src.factorial import *

def test_factorial_positive_integer():
    assert factorial(5) == 120

def test_factorial_zero():
    assert factorial(0) == 1

def test_factorial_one():
    assert factorial(1) == 1

def test_factorial_negative_integer():
    with pytest.raises(ValueError):
        factorial(-2)

def test_factorial_non_integral_value():
    with pytest.raises(ValueError):
        factorial(3.5)

def test_factorial_recursive_positive_integer():
    assert factorial_recursive(5) == 120

def test_factorial_recursive_zero():
    assert factorial_recursive(0) == 1

def test_factorial_recursive_one():
    assert factorial_recursive(1) == 1

def test_factorial_recursive_negative_integer():
    with pytest.raises(ValueError):
        factorial_recursive(-2)

def test_factorial_recursive_non_integral_value():
    with pytest.raises(ValueError):
        factorial_recursive(3.5)

@pytest.mark.parametrize("n, expected", [(4, 24), (6, 720)])
def test_factorial_input_output(n, expected):
    assert factorial(n) == expected

@pytest.mark.parametrize("n, expected", [(4, 24), (6, 720)])
def test_factorial_recursive_input_output(n, expected):
    assert factorial_recursive(n) == expected