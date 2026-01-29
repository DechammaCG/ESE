import pytest
from src.slowsort import slowsort

def test_slowsort_standard():
    seq = [1, 6, 2, 5, 3, 4, 4, 5]
    slowsort(seq)
    assert seq == [1, 2, 3, 4, 4, 5, 5, 6]

def test_slowsort_empty():
    seq = []
    slowsort(seq)
    assert seq == []

def test_slowsort_single():
    seq = [2]
    slowsort(seq)
    assert seq == [2]

def test_slowsort_already_sorted():
    seq = [1, 2, 3, 4]
    slowsort(seq)
    assert seq == [1, 2, 3, 4]

def test_slowsort_reverse():
    seq = [4, 3, 2, 1]
    slowsort(seq)
    assert seq == [1, 2, 3, 4]

def test_slowsort_partial_range():
    seq = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    slowsort(seq, 2, 7)
    assert seq == [9, 8, 2, 3, 4, 5, 6, 7, 1, 0]