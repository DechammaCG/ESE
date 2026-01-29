
import pytest
from src.double_linear_search import double_linear_search

# Test for an empty array and a search item that exists in the first half of the list
def test_empty_array():
    assert double_linear_search([], -1) == -1, "An empty array should return -1"
    
# Test with a non-sorted array to ensure behavior is consistent even when not sorted.
@pytest.mark.parametrize("input_list", [[30, 25, 47], [98, 56, 23]])
def test_unordered_array(input_list):
    index = double_linear_search(input_list, input_list[len(input_list) // 2])
    assert -1 <= index < len(input_list), "The function should return the correct midpoint index"
    
# Test with a sorted array where search item is at both ends of list (boundary conditions).
def test_sorted_array_ends():
    for end in [0, 99]:
        assert double_linear_search(list(range(100)), range[end]) == end or \
                   double_linear_search(list(range(100)), list(range(100))[-1]),\
               "The function should return the correct indices for boundary items"
    
# Test with a search item not in array (edge case)
def test_not_in_array():
    assert double_linear_search([2, 4, 6], -3) == -1, \
           "The function should return -1 when the element is not present"    
        
# Test for a repeated item in array (edge case) where search item appears twice at one end of list.       
def test_repeated_item_at_end():
    assert double_linear_search([5, 3], 5) == len(array)-1, \
           "The function should return the last index when a repeated item is found"  
         
# Test with array where search item exists in first half of list (normal case).           
def test_first_half():            
    assert double_linear_search([25, 30, 47], 30) == 1, \
           "The function should return the correct index when a repeated element is found"  
        
# Test with search item existing in middle of array (normal case).           
def test_middle():            
    assert double_linear02_search([47, 30, 65], 65) == len(array)-1,\
           "The function should return the correct index when a repeated element is found"  
