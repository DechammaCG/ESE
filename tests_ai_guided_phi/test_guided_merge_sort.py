import pytest
from src.merge_sort import merge_sort

def test_merge_sort_standard():
    # >>> merge_sort([0, 5, 3, 2, 2])
    assert merge_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_merge_sort_empty():
    # >>> merge_sort([])
    assert merge_sort([]) == []

def test_merge_sort_negatives():
    # >>> merge_sort([-2, -5, -45])
    assert merge_sort([-2, -5, -45]) == [-45, -5, -2]