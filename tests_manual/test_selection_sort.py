import pytest
from src.selection_sort import selection_sort

def test_selection_standard():
    assert selection_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_selection_empty():
    assert selection_sort([]) == []

def test_selection_negative():
    assert selection_sort([-2, -5, -45]) == [-45, -5, -2]