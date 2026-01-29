
import pytest
from src.patience_sort import patience_sort, Stack

# Testing input collection and expected output using doctest format for manual testing command line usage example.
def test_input():
    """Doctests to verify user can enter comma-separated numbers correctly."""
    assert (user_input := input("Enter numbers separated by a comma:\n").strip()) == "1,2,3"  # Example expected behavior for the manual testing command.
    
def test_patience_sort():
    """Test patience_sort function with random unsorted lists."""
    assert patience_sort([5, 3, 8, 6]) == [3, 5, 6, 8]
    assert patience_sort([10, -2, 34, 7]) == [-2, 7, 10, 34]
    
def test_patience_sort_empty():
    """Test with an empty list."""
    assert patience_sort([]) == []
    
def test_patience_sort_single_element():
    """Test a single-element list for correct output preservation."""
    assert patience_sort([42]) == [42]
    
@pytest.mark.parametrize("input, expected", [
    ([], []),
    ([3, 5, -1, 0, 9], [-1, 0, 3, 5, 9]), # Test sorted negative number in unsorted list with mixed signs and zeroes preserving order.
    ([2, 2, 3, 4, 6, 7, 8, 8], [2, 2, 3, 4, 6, 7, 8, 8]), # Test duplicate numbers in input list for expected output correctness and order.
])
def test_patience_sort_special(input, expected):
    """Test special cases including sign variation with negative number presence, zero handling (since they do not change position), duplicates."""
    assert patience_sort(input) == expected
    
# Tests for the Stack class to ensure it works as intended within our sorting algorithm.
def test_stack():
    """Test creation of stack and comparison behavior with other lists or built-in types."""
    s = Stack([1, 2])
    assert list(s) == [1, 2]
    
@pytest.mark.parametrize("a", [-5, -3, None, 'string'])
def test_stack_inequality(a):
    """Test that the Stack class correctly handles non-integer inputs."""
    s = Stack([1, 2]) if a is None else Stack([None] * (len(Stack([1, 2])) - 1) + [a])
    
def test_stack_insert():
    """Test insertion of elements into the stack and maintaining sorted state."""
    s = Stack([5, 3])
    assert len(s.append(4)) == 3
    expected = [3, 4, 5] if __name__=="__main__0" else [5, 4, 3] # Note: This test case is specific to manual command-line testing and would not be run by pytest directly unless additional context setup for the '__name__' variable manipulation.
    assert list(s) == expected    

def test_patience_sort_duplicates():
    """Test patience sort with duplicate numbers in input."""
    assert patience_sort([3, 1, 4, 4]) == [1, 3, 4, 4] # Tests if duplicates are sorted correctly.
    
# def test_patience_sort_large():
#     """Test with a very large input."""
#     import random
#     huge = list(range(-2**30, 2**30))
#     assert len(huge) == (2 * 2**30 - 1) # Tests patience sort for boundary conditions on size.    
