import pytest
from src.insertion_sort import insertion_sort

def test_insertion_sort_standard():
    assert insertion_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_insertion_sort_empty():
    assert insertion_sort([]) == []

def test_insertion_sort_negatives():
    assert insertion_sort([-2, -5, -45]) == [-45, -5, -2]

def test_insertion_sort_strings():
    assert insertion_sort(['d', 'a', 'b', 'e', 'c']) == ['a', 'b', 'c', 'd', 'e']