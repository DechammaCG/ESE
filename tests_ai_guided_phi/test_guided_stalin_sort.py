import pytest
from src.stalin_sort import stalin_sort

def test_stalin_unordered():
    assert stalin_sort([4, 3, 5, 2, 1, 7]) == [4, 5, 7]

def test_stalin_ordered():
    assert stalin_sort([1, 2, 3, 4]) == [1, 2, 3, 4]

def test_stalin_duplicates():
    assert stalin_sort([4, 5, 5, 2, 3]) == [4, 5, 5]

def test_stalin_drop_end():
    assert stalin_sort([6, 11, 12, 4, 1, 5]) == [6, 11, 12]

def test_stalin_drop_most():
    assert stalin_sort([5, 0, 4, 3]) == [5]

def test_stalin_reverse():
    assert stalin_sort([5, 4, 3, 2, 1]) == [5]