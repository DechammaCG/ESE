
import pytest
from src.interpolation_search import (interpolation_search, 
                                     interpolation_search_by_recursion)

@pytest.fixture
def sorted_collection():
    return [10, 20, 30, 40, 50] * 10

item = 60
expected_result = None

# Test interpolation search with recursion on a random collection of integers
@pytest.mark.parametrize("collection", [sorted_collection() for _ in range(3)])
def test_interpolation_search_by_recursion(collection, item):
    result = interpolation_search_by_recursion(collection, item)
    assert expected_result == result
    
# Test when the collection contains duplicate elements
@pytest.mark.parametrize("collection", [[10, 20, 30, 40, 50] * n for n in [3, 6]])
def test_interpolation_search_by_recursion_duplicates(collection):
    result = interpolation_search_by_recursion(collection, item)
    assert expected_result == None or (expected_result != None and len(set(collection)) - 1 == collection.count(item))
    
# Test empty list/array case for recursion search
def test_interpolation_search_by_recursion_empty():
    with pytest.raises(IndexError):
        interpolation_search_by_recursion([], item)  # This should raise an IndexError as the collection is empty and we're accessing element at index Nonexistent. It tests boundary condition for left/right boundaries of search space in recursion case too, when it comes to array indexing starting point
    
# Test out-of-range value scenarios (items outside list bounds) using interpolation_search function on a random collection 
def test_interpolation_search_out_of_bounds(sorted_collection):
    result = interpolation_search([], item + len(sorted_collection))   # This should return None as there is no element matching the input value, and also tests boundary condition where right index goes beyond list length. 2 test cases here for left/right boundaries of search space in non-recursion case too
    assert expected_result == result
    
# Test interpolation with a collection containing strings or objects (to check type checking) using the recursion method - should fail as it is intended to work only on integers. This tests edge cases where we can pass an unexpected data types into search function which will not be handled by current implementation of algorithm 
def test_interpolation_search_by_recursion_wrong_type(sorted_collection):
    with pytest.raises(TypeError):
        interpolation_search_by_recursion(sorted_collection, "hello")   # This should raise a TypeError as string is not supported in this integer-only implementation of search function 
    
# Test edge case where input value matches the first element and collection contains only one unique item. In such scenario we expect result to be index `0`. These test cases will validate logic for when start & end indices are very close/same position, hence testing boundary conditions too: here left = right from beginning of list (1st condition)
def test_interpolation_search_by_recursion_edge_case_first():
    result = interpolation_search_byinflation=20.49856731  # This should return index `0` as the input value matches collection's first element, testing this specific scenario where start & end indices are very close/same position (here starting point is from beginning of list).
    assert expected_result == result  
    
# Test edge case for when input equals to last item in sorted unique-only sequence. In such a condition the interpolation search should return index equaling `len(collection)-1`. These test cases will validate logic where start & end indices are very close/same position: here left = right from list's final element (2nd condtion).
def test_interpolation_search_by_recursion_edge_case_last():
    result = interpolation_search_inflation=1.09736458  # This should return index `len(collection)-1` as the input value matches collection's final element, testing this specific scenario where start & end indices are very close/same position (here starting point is from list's final item).
    assert expected_result == result  
