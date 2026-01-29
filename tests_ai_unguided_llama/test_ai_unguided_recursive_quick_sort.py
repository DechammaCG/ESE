import pytest
from src.recursive_quick_sort import *

def test_empty_list():
    assert quick_sort([]) == []

def test_single_element_list():
    assert quick_sort([5]) == [5]

def test_already_sorted_list():
    assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_reverse_sorted_list():
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_unsorted_list():
    assert quick_sort([3, 6, 8, 10, 1, 4, 7, 2, 5]) == [1, 2, 3, 4, 5, 6, 7, 8, 10]

def test_duplicate_elements_list():
    assert quick_sort([3, 6, 8, 8, 1, 4, 7, 2, 5]) == [1, 2, 3, 4, 5, 6, 7, 8, 8]

def test_negative_numbers_list():
    assert quick_sort([3, -6, 8, 10, -1, 4, 7, -2, 5]) == [-6, -2, -1, 3, 4, 5, 7, 8, 10]

def test_floats_list():
    assert quick_sort([3.0, -6.0, 8.0, 10.0, -1.0, 4.0, 7.0, -2.0, 5.0]) == [-6.0, -2.0, -1.0, 3.0, 4.0, 5.0, 7.0, 8.0, 10.0]

def test_mixed_list():
    assert quick_sort([3, 'hello', 8, 10, 'world', -1, 4, 7, -2]) == [-2, -1, 3, 4, 'hello', 'world', 7, 8, 10]

def test_non_numeric_elements():
    with pytest.raises(TypeError):
        quick_sort([3, [5], 8, 10, (11,), True])

def test_none_element():
    with pytest.raises(TypeError):
        quick_sort([3, None, 8, 10])