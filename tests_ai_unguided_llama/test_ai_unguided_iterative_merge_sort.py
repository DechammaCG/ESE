import pytest
from src.iterative_merge_sort import *

def test_iter_merge_sort_empty_list():
    assert iter_merge_sort([]) == []

def test_iter_merge_sort_single_element():
    assert iter_merge_sort([5]) == [5]

def test_iter_merge_sort_two_elements():
    assert iter_merge_sort([3, 2]) == [2, 3]

def test_iter_merge_sort_multiple_elements():
    assert iter_merge_sort([5, 9, 8, 7, 1, 2, 7]) == [1, 2, 5, 7, 7, 8, 9]

def test_iter_merge_sort_negative_numbers():
    assert iter_merge_sort([-2, -9, -1, -4]) == [-9, -4, -2, -1]

def test_iter_merge_sort_floats():
    assert iter_merge_sort([0.3, 0.2, 0.1]) == [0.1, 0.2, 0.3]

def test_iter_merge_sort_strings():
    assert iter_merge_sort(['c', 'b', 'a']) == ['a', 'b', 'c']

