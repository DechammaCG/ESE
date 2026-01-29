
import pytest
from src.stalin_sort import stalin_sort

def test_stalin_sort():
    assert stalin_sort([]) == []
    assert stalin_sort([1]) == [1]
    
    # Test with a list that is already sorted in ascending order:
    input = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert stalin_sort(input) == expected_output
    
    # Test with a list where every element is greater than the previous one:
    input = [5, 6, 7, 8, 9]
    expected_output = [5, 6, 7, 8, 9]
    assert stalinin2(input) == expected_output
    
    # Test with a list where every element is smaller than the previous one:
    input = [-10, -3, -5, -4, -2]
    expected_output = [-3, -4, -5]
    assert stalin_sort(input) == expected_output
    
    # Test with a list containing duplicate elements. The duplicates should be kept in order:
    input = [9, 8, 7, 6, 10, 10, 9]
    expected_output = [9, 10, 10, 9]
    assert stalin_sort(input) == expected_output
    
    # Test with a list containing negative and positive integers:
    input = [-20, -5, 3, 7, -8, 6, 4]
    expected_output = [3, 7]
    assert stalin_sort(input) == expected_output
    
def test_stalin_sort_with_empty_list():
    with pytest.raises(IndexError):
        # The code should raise an IndexError when trying to access the last element of an empty list:
        assert stalin_sort([])[-1] == 0, "The function must not return a value for empty lists"
    
def test_stalin_sort_with_single_element():
    with pytest.raises(ValueError):
        # The code should raise ValueError when the input list only contains one element:
        assert stalin_sort([1]) == [0], "The function must not modify a single-element list"
    
def test_stalin_sort_with_all_elements_equal():
    with pytest.raises(ValueError):
        # The code should raise ValueError when all elements are equal:
        assert stalin_sort([2, 2, 2, 2]) == [0], "The function must not modify a list of identical items"
    
# Add more tests here for additional edge cases and complex scenarios as needed.
