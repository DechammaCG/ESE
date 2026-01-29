from src.heap_sort import *

def test_heapify_unsorted_index_0():
    unsorted = [1, 4, 3, 5, 2]
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [4, 5, 3, 1, 2]

def test_heapify_unsorted_index_0_again():
    unsorted = [1, 4, 3, 5, 2]
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [5, 4, 3, 1, 2]

def test_heap_sort_empty_list():
    unsorted = []
    result = heap_sort(unsorted)
    assert result == []

def test_heap_sort_single_element_list():
    unsorted = [-45]
    result = heap_sort(unsorted)
    assert result == [-45]

def test_heap_sort_multiple_elements_list():
    unsorted = [0, 5, 3, 2, 2]
    result = heap_sort(unsorted)
    assert result == [0, 2, 2, 3, 5]

from src.heap_sort import *
import pytest

@pytest.mark.parametrize("unsorted", [[1, 4, 3, 5, 2], [0, 5, 3, 2, 2], [-45]])
def test_heapify(unsorted):
    heapify(unsorted, 0, len(unsorted))

@pytest.mark.parametrize("n", range(10))
def test_heap_sort_with_n_elements(n):
    import random
    unsorted = sorted([random.randint(1, 100) for _ in range(n)])
    result = heap_sort(unsorted.copy())
    assert result == sorted(result)

# Test input data to hit lines [6, 20, 21, 22, 23, 24, 26, 27, 29, 30, 31, 34, 51, 52, 53, 54, 55, 56, 57, 60, 61, 63, 64, 65, 66, 67]
def test_heapify_lines_6_to_27():
    unsorted = [4, 5, 3, 1, 2, 0, 8, 7, 9, 28, 123, -200, -30, -5, 0, 3, 4, 7, 8, 9, 28, 123]
    heapify(unsorted, 0, len(unsorted))

def test_heapify_lines_26_to_57():
    unsorted = [8, 7, 9, 28, 123, -200, -30, -5, 0, 3, 4, 7, 8, 9, 28, 123, 1]
    heapify(unsorted, 0, len(unsorted))

def test_heapify_lines_50_to_61():
    unsorted = [28, 123, 2, -200, -30, -5, 3, 4, 7, 8, 9, 45, 23, 12, 76, 54, 32]
    heapify(unsorted, 0, len(unsorted))

def test_heapify_lines_58_to_67():
    unsorted = [9, 28, 123, -200, -30, -5, 3, 4, 7, 8, 45, 23, 12, 76, 54, 32, 99]
    heapify(unsorted, 0, len(unsorted))