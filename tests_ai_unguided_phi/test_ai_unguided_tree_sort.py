
import pytest
from src.tree_sort import tree_sort

# Test data and expected outcomes for various scenarios
TESTS = [
    # Normal case with mixed values
    ([5, -1, 4, 37, 6, 1], [-3, 1, 4, 5, 6, 37]),
    
    # Edge case when the array is empty
    ([], []),
    
    # Boundary case with a single element in the list (already sorted)
    ([-3, -2, -1, 0, 1, 2, 3], [-3, -2, -1, 0, 1, 2, 3]),
    
    # Test for large input with a mix of positive and negative values to ensure the tree is balanced
    ([5, -6, 8, 9, 1, -4, -7, 10], [-7, -6, -4, 1, 1, 5, 8, 9, 10]),
    
    # Test with all negative values in the list (sorted order)
    ([-3, -2, -1, -4, -5], [-5, -4, -3, -2, -1]),
]

@pytest.mark.parametrize("input_list, expected", TESTS)
def test_tree_sort(input_list, expected):
    assert tree_sort(input_list) == tuple(expected), f"Failed for input: {input_list}"
