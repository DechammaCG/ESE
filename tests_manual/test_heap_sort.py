import pytest
from src.heap_sort import heap_sort, heapify

def test_heapify_first_pass():
    unsorted = [1, 4, 3, 5, 2]
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [4, 5, 3, 1, 2]

def test_heap_sort_standard():
    assert heap_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_heap_sort_mixed():
    assert heap_sort([3, 7, 9, 28, 123, -5, 8, -30, -200, 0, 4]) == [-200, -30, -5, 0, 3, 4, 7, 8, 9, 28, 123]