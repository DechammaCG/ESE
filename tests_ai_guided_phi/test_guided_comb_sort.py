import pytest
from src.comb_sort import comb_sort

def test_comb_sort_standard():
    assert comb_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_comb_sort_empty():
    assert comb_sort([]) == []

def test_comb_sort_large_range():
    assert comb_sort([99, 45, -7, 8, 2, 0, -15, 3]) == [-15, -7, 0, 2, 3, 8, 45, 99]