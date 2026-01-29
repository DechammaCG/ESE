import pytest
from src.quick_sort import quick_sort

def test_quick_sort_standard():
    assert quick_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_quick_sort_empty():
    assert quick_sort([]) == []

def test_quick_sort_negatives():
    assert quick_sort([-2, 5, 0, -45]) == [-45, -2, 0, 5]