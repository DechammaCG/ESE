from src.double_sort import *

def test_double_sort_empty_collection():
    assert double_sort([]) == []

def test_double_sort_single_element_collection():
    assert double_sort([5]) == [5]

def test_double_sort_duplicate_elements():
    assert double_sort([-2, -1, 0, 1, 2]) == [0, -1, -2, 1, 2]

def test_double_sort_negative_positive_elements():
    assert double_sort([-3, 10, 16, -42, 29]) == [-42, -3, 10, 16, 29]

def test_double_sort_negative_elements_only():
    assert double_sort([-5, -6, -7]) == [-7, -6, -5]

def test_double_sort_positive_elements_only():
    assert double_sort([2, 1, 4, 3]) == [2, 4, 3, 1]

def test_double_sort_all_negative_elements():
    assert double_sort([-10, -20, -30]) == [-30, -20, -10]

def test_double_sort_all_positive_elements():
    assert double_sort([5, 15, 25]) == [5, 15, 25]

def test_double_sort_empty_collection_with_none():
    assert double_sort([None]) == [None]

def test_double_sort_duplicate_none_values():
    assert double_sort([2, None, 4, None, 6]) == [2, None, 4, None, 6]

def test_double_sort_negative_none_positive():
    assert double_sort([-3, None, 10, None, 16]) == [-3, None, 10, None, 16]

def test_double_sort_none_at_start_and_end():
    assert double_sort([None, 5, 10, None, None]) == [5, 10, None, None, None]

def test_double_sort_none_in_middle():
    assert double_sort([-3, 5, None, 10, None]) == [-3, 5, None, 10, None]