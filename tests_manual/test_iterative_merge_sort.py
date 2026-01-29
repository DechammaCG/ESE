import pytest
from src.iterative_merge_sort import iter_merge_sort

def test_iter_merge_sort_standard():
    # >>> iter_merge_sort([5, 9, 8, 7, 1, 2, 7])
    assert iter_merge_sort([5, 9, 8, 7, 1, 2, 7]) == [1, 2, 5, 7, 7, 8, 9]

def test_iter_merge_sort_strings():
    # >>> iter_merge_sort(['c', 'b', 'a'])
    assert iter_merge_sort(['c', 'b', 'a']) == ['a', 'b', 'c']

def test_iter_merge_sort_floats():
    # >>> iter_merge_sort([0.3, 0.2, 0.1])
    assert iter_merge_sort([0.3, 0.2, 0.1]) == [0.1, 0.2, 0.3]

def test_iter_merge_sort_negatives():
    # >>> iter_merge_sort([-2, -9, -1, -4])
    assert iter_merge_sort([-2, -9, -1, -4]) == [-9, -4, -2, -1]