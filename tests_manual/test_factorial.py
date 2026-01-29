import pytest
from src.factorial import factorial, factorial_recursive

def test_factorial_standard():
    assert factorial(5) == 120
    assert factorial(0) == 1
    assert factorial_recursive(6) == 720

def test_factorial_errors():
    with pytest.raises(ValueError, match="only accepts integral values"):
        factorial(0.5)
    with pytest.raises(ValueError, match="not defined for negative values"):
        factorial_recursive(-1)