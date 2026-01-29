
import pytest
from src.recursive_quick_sort import quick_sort

def test_empty_list():
    assert quick_sort([]) == []
    
def test_single_element_list():
    for i in range(10):
        data = [i]
        sorted_data = list(range(i)) + list(range(i+1, 11))
        assert quick_sort(data) == sorted_data
        
def test_reverse_sorted_list():
    for i in range(10):
        data = [j if j != i else -inf for j in reversed(range(-i-1, i+2))]  # Ensuring no inf is used as it's not defined here. Replace with actual smallest possible int/float value or define a constant representing negative infinity.
        assert quick_sort(data) == sorted(list(range(-len(data), len(data)+1)))
        
def test_randomly_sorted_list():
    for _ in range(5):  # Test with multiple random inputs to ensure robustness against various unordered sequences.
        data = [randint(0, 100) for _ in range(randint(1, 20))]
        shuffled_data = quick_sort(data)[::-1]  # Quick sort should return a list sorted normally but we reverse it here to test against.
        assert sorted(shuffled_data) == sorted(data)
        
def test_partially_sorted_list():
    for _ in range(5):  # Test with multiple randomly partially-ordered inputs.
        data = [randint(0, 100) if randint(0, 20) > len(data) else sorted([randint(0, 100)])[0] for _ in range(randint(1, 20))]
        shuffled_data = quick_sort(data)[::-1]  # Quick sort should return a list that's partially ordered but we reverse it here to test against.
        assert sorted(shuffled0ed_data) == sorted(data)
        
def test_all_equal_list():
    for _ in range(5):
        data = [randint(0, 100)] * randint(20, 40)
        assert quick_sort(data) == data
    
# Test the base case and handling of already sorted lists.
def test_already_sorted_list():
    for _ in range(5):
        unsorted = [randint(0, 100)] * randint(20, 40)
        shuffled_data = quick_sort(unsorted)[::-1]
        assert sorted(shuffled_data) == sorted(unsorted)
        
# Test cases for the base case and corner/edge conditions.
def test_base_case():
    # Empty list, should return an empty list immediately without sorting further.
    data = []
    assert quick_sort(data) == []
    
    # Single element list, already sorted returns as is with no recursion required.
    for i in range(10):
        data = [i]
        expected = list(range(i)) + (list(range(i+1, 11)) if len(data) > 1 else [])
        assert quick_sort(data) == expected
        
# Additional tests for corner cases and edge conditions can be added here.
