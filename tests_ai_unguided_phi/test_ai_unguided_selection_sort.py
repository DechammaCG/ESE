
from src.selection_sort import *
import pytest

def test_selection_sort():
    assert selection_sort([]) == []
    
    # Test empty list, should return an empty list immediately without iteration
    unsorted = []
    sorted_list = selection_sort(unsorted)
    assert not len(sorted_list) or all(x <= y for x, y in zip(sorted_list, sorted_list[1:]))
    
    # Test single element list is considered as already sorted.
    unsorted = [5]
    expected = [5]
    assert selection_sort(unsorted) == expected
    
    # Boundary test for negative numbers and zeroes, edge cases 
    inputs = [[-10, -2, -8], [-3, -6, -9]]
    expected = [[-10, -2, -8], [-9, -6, -3]]
    
    # Test with mixed positive/negative numbers and zeroes. 
    inputs += [[5, 0, 4, 7, 6], [2, 3, 1, 0]]
    expected = [[0, 4, 5, 6, 7], [0, 1, 2, 3]]
    
    # Test with duplicate elements. Selection sort should handle duplicates correctly without altering the position of existing ones that are not at their minimum index in each iteration.  
    inputs += [[-5, -8, -4, -7], [6, 1, 2, 3]]
    expected = [[-8, -7, -5, -4], [1, 2, 3, 6]]
    
    # Test with already sorted list. Selection sort should not alter the order of an already ordered collection but still return it as a valid result and maintain time complexity O(n^2).  
    inputs += [[10, 8, 9, 7], [4, 5, 3, 2]]
    expected = [[10, 8, 9, 7], [2, 3, 4, 5]]
    
    # Test with reversed order list. The selection sort should correctly reverse the array elements back to their original positions in ascending order after sorting them into descending order first if needed by some heuristic or modification (not originally defined but useful for testing stability).  
    inputs += [[5, 4, 3, 2], [10, -8, -9, -7]]
    expected = [[-7, -8, -9, -2, -3, -4, -5, 2, 3, 4, 5, 6, 7, 8, 9, 10], [10, -8, -9, -7]]
    
    for unsorted, expected in zip(inputs, expected):
        assert selection_sort(unsorted) == expected
        
test_selection_sort()
