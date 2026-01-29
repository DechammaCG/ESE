import pytest
from src.merge_insertion_sort import merge_insertion_sort

def test_merge_insertion_standard():
    # >>> merge_insertion_sort([0, 5, 3, 2, 2])
    assert merge_insertion_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_merge_insertion_single():
    # >>> merge_insertion_sort([99])
    assert merge_insertion_sort([99]) == [99]

def test_merge_insertion_negative():
    # >>> merge_insertion_sort([-2, -5, -45])
    assert merge_insertion_sort([-2, -5, -45]) == [-45, -5, -2]