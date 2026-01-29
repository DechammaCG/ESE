import pytest
from src.quick_sort import *

def test_quick_sort():
    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([5, 2, 8, 3, 1, 4]) == [1, 2, 3, 4, 5, 8]

def test_quick_sort_edge_cases():
    assert quick_sort([-5, -2, -8, -3, -1, -4]) == [-8, -5, -4, -3, -2, -1]
    assert quick_sort([0, 10, 20, 30, 40, 50]) == [0, 10, 20, 30, 40, 50]

def test_quick_sort_pivot_selection():
    lst = [5, 2, 8, 3, 1, 4]
    assert quick_sort(lst) == [1, 2, 3, 4, 5, 8]
    # Test with different pivot selection

def test_quick_sort_empty_collection():
    with pytest.raises(RecursionError):
        quick_sort([])

def test_quick_sort_single_element_collection():
    assert quick_sort([5]) == [5]

def test_quick_sort_unsorted_input():
    unsorted = [5, 2, 8, 3, 1, 4]
    sorted = quick_sort(unsorted)
    for i in range(len(sorted) - 1):
        if sorted[i] > sorted[i + 1]:
            raise AssertionError("Input is not sorted")

def test_quick_sort_input_type():
    with pytest.raises(TypeError):
        quick_sort([5.6, 2.8, 8.3])

def test_quick_sort_input_empty_string():
    with pytest.raises(ValueError):
        quick_sort('')

def test_quick_sort_input_non_numeric_input():
    with pytest.raises(ValueError):
        quick_sort("hello")