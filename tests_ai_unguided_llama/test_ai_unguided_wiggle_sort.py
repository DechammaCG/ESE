import pytest
from src.wiggle_sort import *

def test_wiggle_sort():
    assert wiggle_sort([3, 5, 2, 1, 6, 4]) == [3, 5, 1, 6, 2, 4]
    assert wiggle_sort([1, 2, 3, 4, 5]) == [1, 3, 2, 5, 4]
    assert wiggle_sort([]) == []
    assert wiggle_sort([1]) == [1]
    assert wiggle_sort([1, 2]) == [1, 2]

def test_wiggle_sort_edge_cases():
    with pytest.raises(TypeError):
        wiggle_sort("123")
    with pytest.raises(TypeError):
        wiggle_sort(123)

def test_wiggle_sort_duplicates():
    assert wiggle_sort([1, 1, 1, 1]) == [1, 1, 1, 1]

def test_wiggle_sort_negative_numbers():
    assert wiggle_sort([-3, -2, -1, 0, 1, 2]) == [-3, -1, -2, 0, 2, 1]
    with pytest.raises(TypeError):
        wiggle_sort([1, -2, 3])

def test_wiggle_sort_empty_array():
    assert wiggle_sort([]) == []