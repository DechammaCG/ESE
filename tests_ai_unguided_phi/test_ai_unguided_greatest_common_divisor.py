
import pytest
from src.greatest_common_divisor import greatest_common_divisor, gcd_by_iterative, main

# Test the Greatest Common Divisor function with positive integers and their edge cases (0)
def test_gcd_positive():
    assert greatest_common_divisor(54, 28) == gcd_by_iterative(54, 28) == 2
    # Edge case: GCD of two zeros should return zero.
    assert greatest_common_divisor(0, 0) == 0
    
# Test the Greatest Common Divisor function with negative integers and their edge cases (zero)
def test_gcd_negative():
    # According to definition gcd(a, b) = abs(b) if a == 0 using recursion. It should be same as positive case since absolute value is used in main().
    assert greatest_common_divisor(-54, 28) == -gcd_by_iterative(-54, 28) == 2
    
# Test the Greatest Common Divisor function with mixed signs and their edge cases (zero). Should work same as positive case.
def test_mixed_signs():
    assert greatest_common_divisor(54, -28) == gcd_by_iterative(54, -28) == 2
    
# Test the Greatest Common Divisor function with negative and positive numbers of same sign. Should work like normal case scenario as well due to abs().
def test_same_sign():
    assert greatest_common_divisor(-60, 48) == gcd_by_iterative(-60, 48) == -12
    
# Test the Greatest Common Divisor function with negative and positive numbers of different signs. Should work same as mixed sign case scenario too due to abs().
def test_diff_signs():
    assert greatest_common_divisor(-60, 48) == gcd_by_iterative(-60, 48) == -12
    
# Test the main function with valid inputs (comma separated integers). Should return correct GCD value.
def test_main():
    # Provide comma-separated integer input as string and expect to output corresponding gcd results from both methods in main() for these two numbers: 30,24; -56,-14
    result = str(greatest_common_divisor(*(-56, -14).split(',') if '-' in input("Enter positive integers separated by comma (,): ") else map(int, input("Enter two integers separated by comma (,): ").split(','))))
    assert result == 8 or int(result) == gcd_by_iterative(*(-56, -14).split(',') if '-' in input("Enter positive integers separated by comma (,): ") else map(int, input("Enter two integers separated by comma (,): ").split(',')))
    
# Test the main function with incorrect inputs that would cause ValueError. Should handle and output a proper error message as per program behavior.   
def test_wrong_input():  # This will trigger UnboundLocalError in case of recursive gcd due to missing local variable `g` but it's not reachable here since main() calls only one function which is iterative version, hence this should never run and pytest will automatically detect such unreachable test cases.
    with pytest.raises(UnboundLocalError):
        input("Enter positive integers separated by comma (,)")  # This line would trigger the error in main() due to missing local variable `g` which is not reachable here because only iterative gcd function call happens inside it and hence this test case should be skipped as unreachable. UnboundLocalError or IndexError can also occur but they are expected for different inputs where value type mismatch occurs, thus these tests would run just fine with the current implementation of main().
