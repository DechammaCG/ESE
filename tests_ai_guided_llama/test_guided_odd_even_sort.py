from src.odd_even_sort import *

def test_odd_even_sort_empty_list():
    assert odd_even_sort([]) == []

def test_odd_even_sort_single_element_list():
    assert odd_even_sort([1]) == [1]

def test_odd_even_sort_already_sorted_list():
    assert odd_even_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_odd_even_sort_unsorted_list():
    assert odd_even_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_odd_even_sort_negative_numbers():
    assert odd_even_sort([-10, -9, -8, -7, -6]) == [-10, -9, -8, -7, -6]

def test_odd_even_sort_duplicates():
    assert odd_even_sort([1, 2, 2, 3, 4, 5]) == [1, 2, 2, 3, 4, 5]