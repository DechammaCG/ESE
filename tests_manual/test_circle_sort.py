import pytest
from src.circle_sort import circle_sort

def test_circle_sort_standard():
    assert circle_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_circle_sort_empty():
    assert circle_sort([]) == []

def test_circle_sort_negatives():
    assert circle_sort([-2, 5, 0, -45]) == [-45, -2, 0, 5]

def test_circle_sort_all_cases():
    collections = ([], [0, 5, 3, 2, 2], [-2, 5, 0, -45])
    for col in collections:
        assert circle_sort(col) == sorted(col)