import pytest
from src.greatest_common_divisor import *

def test_gcd_zero(a: int = 10) -> None:
    assert greatest_common_divisor(0, a) == abs(a)

def test_gcd_nonzero(a: int = 10, b: int = 15) -> None:
    assert greatest_common_divisor(a, b) == greatest_common_divisor(b, a)
    assert greatest_common_divisor(-a, b) == greatest_common_divisor(a, b)
    assert greatest_common_divisor(-a, -b) == greatest_common_divisor(a, b)

def test_gcd_recursive() -> None:
    assert greatest_common_divisor(20, 10) == 10
    assert greatest_common_divisor(15, 20) == 5

def test_gcd_iterative() -> None:
    assert gcd_by_iterative(20, 10) == 10
    assert gcd_by_iterative(15, 20) == 5

def test_input_validation() -> None:
    with pytest.raises(IndexError):
        greatest_common_divisor(1, 2)
    with pytest.raises(UnboundLocalError):
        greatest_common_divisor(1, 0)

def test_gcd_output() -> None:
    assert greatest_common_divisor(-10, 15) == 5
    assert greatest_common_divisor(20, -10) == 10

def test_main_function() -> None:
    with pytest.raises(IndexError):
        input("Enter two integers separated by comma (,): ").split(",")
    with pytest.raises(UnboundLocalError):
        greatest_common_divisor(1, 0)
    print("greatest_common_divisor(1, 2) = ", greatest_common_divisor(1, 2))
    
def test_gcd_iterative_output() -> None:
    assert gcd_by_iterative(-10, 15) == 5
    assert gcd_by_iterative(20, -10) == 10