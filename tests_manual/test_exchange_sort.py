import pytest
from src.exchange_sort import exchange_sort

def test_exchange_sort_reverse():
    assert exchange_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_exchange_sort_negatives():
    assert exchange_sort([-1, -2, -3]) == [-3, -2, -1]

def test_exchange_sort_mixed():
    assert exchange_sort([0, 10, -2, 5, 3]) == [-2, 0, 3, 5, 10]