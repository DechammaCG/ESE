import pytest
from src.recursive_mergesort_array import merge

def test_merge_descending():
    assert merge([10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def test_merge_ascending():
    assert merge([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def test_merge_mixed():
    assert merge([10, 22, 1, 2, 3, 9, 15, 23]) == [1, 2, 3, 9, 10, 15, 22, 23]

def test_merge_single():
    assert merge([100]) == [100]

def test_merge_empty():
    assert merge([]) == []