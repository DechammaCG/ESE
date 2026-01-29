import pytest
from src.pancake_sort import pancake_sort

def test_pancake_sort_standard():
    assert pancake_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_pancake_sort_empty():
    assert pancake_sort([]) == []

def test_pancake_sort_negative():
    assert pancake_sort([-2, -5, -45]) == [-45, -5, -2]