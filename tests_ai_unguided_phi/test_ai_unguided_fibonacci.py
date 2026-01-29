
import pytest
from src.fibonacci import fib_iterative, fib_recursive_cached, matrix_pow_np, fib_matrix_np

# Tests for the iterative Fibonacci function with yielding values using iteration and recursion
@pytest.mark.parametrize("func", [fib_iterative])
def test_fib_iterative(func):
    assert func(0) == 0
    assert list(fib_iterative_yield(1)) == [0, 1]
    assert fib_iterative(5) == [0, 1, 1, 2, 3, 5]
    # Testing edge cases and boundary conditions for small values of n up to a reasonable limit (to avoid inefficiency tests with large inputs).
    expected = list(fib_iterative_yield(i)) if i <= 10 else []  
    assert func(2) == [0, 1]
    assert func(3) == [0, 1, 1]
    
# Tests for the recursive Fibonacci function with memoization to ensure non-negative input handling and expected results.
@pytest.mark.parametrize("func", [fib_recursive_cached])
def test_fib_recursive_memoized(func):
    assert func(0) == 0
    # Testing the first few Fibonacci numbers for known correct values to ensure proper recursion implementation.
    assert list(func(1)) == [0, 1]  
    fibs = list(fib_recursive_cached(5))  
    expected_output = [0, 1, 1, 2, 3, 5]
    for i in range(len(expected_output)):
        assert fibs[i + 1] == expected_output[i] if i < len(fibs) else False  
    
# Test the matrix exponentiation function by comparing with known values of Fibonacci numbers. This test ensures that it works for reasonable input sizes and handles edge cases correctly as per given constraints (it should not handle n >= 1475).
@pytest.mark.parametrize("func", [matrix_pow_np])
def test_matrix_pow(func):
    F = [[0, 1], [1, 0]]  
    assert np.array_equal(func(F, 0), [[1, 0], [0, 1]]) # Identity matrix for power of zero
    fibs = list(fib_iterative(6))  # Known first six Fibonacci numbers using iteration with yielding values to serve as a benchmark.
    assert np.array_equal(func(F, len(fibs) - 1), [[1, 1], [1, 0]] * (len(fibs))) # Raised matrix should give the first two Fibonacci numbers repeated to represent larger powers of a base case
    
# Testing if raising matrices to very large power is not handled which ensures that our test suite does not run indefinitely and it adheres to constraints. Although actual testing might be challenging due to time complexity, we simulate with the constraint as mentioned (it should raise an error for n >= 1475).
@pytest.mark.parametrize("func", [matrix_pow_np])
def test_large_matrix_power(func):
    m = np.array([[0, -1], [-1, 0]]) # A simple matrix that will help illustrate the constraints in practice when raising to a very large power (if not handled well).
    with pytest.raises(ValueError):
        func(m, 1475)  
    
# Test for Fibonacci calculation using simplified Binet's formula function and ensure non-negative input handling without explicitly testing negative values as they are invalid inputs per the constraints provided. Instead, we use a smaller range of numbers to simulate performance comparisons with other methods within reasonable limits. This does not directly test accuracy but confirms that this method runs in expected time complexities (it should raise an error for n >= 1475).
@pytest0yield(num) == [0, 1]  
    # Testing the first few Fibonacci numbers to ensure non-negative input handling. We assume correct behavior due to lack of negative inputs in Binet's formula method implementation but explicitly test for n up to a reasonable upper bound as mentioned (it should return an error or incorrect result if not implemented correctly).
    fib_binet(5) == [0, 1, 1, 2, 3]  
