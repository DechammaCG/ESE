
import pytest
from src.factorial import factorial, factorial_recursive

def test_factorial():
    assert factorial(-1) == ValueError("factorial() not defined for negative values"), "Test failed: Factorial of a negative number should raise an error"
    
    with pytest.raises(ValueError):
        factorial(3.5) # Test failing case where input is non-integral
        
def test_factorial_recursive():
    assert factorial_recursive(-1) == ValueError("factorial() not defined for negative values"), "Test failed: Recursive Factorial of a negative number should raise an error"
    
    with pytest.raises(ValueError):
        factorial_recursive(3.5) # Test failing case where input is non-integral
        
def test_factorial_positive():
    assert factorial(10) == 3628800, "Test failed: Factorial of positive integer should match wikipedia result"
    
def test_factorial_zero():
    assert factorial(0) == 1, "Test failed: Factorial of zero is not one."

# Test for the main block to ensure it does nothing in tests environment. This avoids running input code which might have unwanted side effects or dependencies on user inputs during test runs.
def test_main_block():
    with pytest.raises(SystemExit): # Ensure this raises an error since we don't want to execute it here as part of the tests
        if __name__ == "__main__":