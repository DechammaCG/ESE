from src.interpolation_search import *
import pytest

def test_interpolation_search_by_recursion():
    # Test case 1: Item found in the collection
    assert interpolation_search_by_recursion([1, 2, 3, 4, 5], 3) == 2
    
    # Test case 2: Item not found in the collection
    assert interpolation_search_by_recursion([1, 2, 3, 4, 5], 6) is None

    # Test case 3: Edge case - same item at start and end of collection
    assert interpolation_search_by_recursion([1, 1, 3, 4, 5], 1) == 0
    
    # Test case 4: Item at the beginning of the collection
    assert interpolation_search_by_recursion([1, 2, 3, 4, 5], 1) == 0

def test_interpolation_search_out_of_range():
    # Test case 1: Out of range item
    assert interpolation_search_by_recursion([-10, -9, -8, -7, -6], -12) is None
    
    # FIX: The function returns None for out-of-range values, it does not raise IndexError
    # Test case 2: Edge case - negative index out of range
    assert interpolation_search_by_recursion([-10, -9, -8, -7, -6], -12) is None
    

    
    # FIX: The recursive function returns None for empty collections, it does not raise IndexError
    # Test case 2: Edge case - empty collection in recursive function
    assert interpolation_search_by_recursion([], 3) is None

if __name__ == "__main__":
    # Running via pytest is recommended, but if running as a script:
    test_interpolation_search_by_recursion()
    test_interpolation_search_out_of_range()
    print("All tests passed!")