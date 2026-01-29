import pytest
from src.patience_sort import patience_sort

def test_patience_standard():
    assert patience_sort([1, 9, 5, 21, 17, 6]) == [1, 5, 6, 9, 17, 21]

def test_patience_empty():
    assert patience_sort([]) == []

def test_patience_negatives():
    assert patience_sort([-3, -17, -48]) == [-48, -17, -3]