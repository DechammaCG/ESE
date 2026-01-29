import pytest
from src.double_sort import double_sort

def test_double_sort_odd_negatives():
    assert double_sort([-1, -2, -3, -4, -5, -6, -7]) == [-7, -6, -5, -4, -3, -2, -1]

def test_double_sort_even_negatives():
    assert double_sort([-1, -2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2, -1]

def test_double_sort_validation():
    arr = [-3, 10, 16, -42, 29]
    assert double_sort(arr) == sorted([-3, 10, 16, -42, 29])