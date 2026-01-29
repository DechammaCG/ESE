import pytest
from src.bogo_sort import bogo_sort

def test_bogo_sort_standard():
    # Warning: Bogosort is highly inefficient; use small lists for testing
    assert bogo_sort([3, 1, 2]) == [1, 2, 3]

def test_bogo_sort_empty():
    assert bogo_sort([]) == []

def test_bogo_sort_negatives():
    assert bogo_sort([-2, -5, -45]) == [-45, -5, -2]