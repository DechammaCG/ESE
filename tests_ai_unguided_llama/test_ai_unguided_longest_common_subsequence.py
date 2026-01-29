from src.interpolation_search import *
import pytest

def test_interpolation_search_by_recursion():
    # Test case 1: Item found
    assert interpolation_search_by_recursion([1, 2, 3, 4, 5], 3) == 2
    
    # Test case 2: Item not found
    assert interpolation_search_by_recursion([1, 2, 3, 4, 5], 6) is None

    # Test case 3: Edge case - same item at start
    assert interpolation_search_by_recursion([1, 1, 3, 4, 5], 1) == 0
    
    # Test case 4: Item at the beginning
    assert interpolation_search_by_recursion([1, 2, 3, 4, 5], 1) == 0

def test_interpolation_search_out_of_range():
    # FIX: Assert None instead of expecting an IndexError crash
    assert interpolation_search_by_recursion([-10, -9, -8, -7, -6], -12) is None
    assert interpolation_search_by_recursion([-10, -9, -8, -7, -6], 100) is None
    
def test_interpolation_search_empty_collection():
    # FIX: Recursive search on empty list should return None
    assert interpolation_search_by_recursion([], 3) is None

if __name__ == "__main__":
    test_interpolation_search_by_recursion()
    test_interpolation_search_out_of_range()
    test_interpolation_search_empty_collection()