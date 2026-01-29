import pytest
from src.intro_sort import *

def test_insertion_sort():
    assert insertion_sort([4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]) == [1, 2, 4, 6, 7, 8, 8, 12, 14, 14, 22, 23, 27, 45, 56, 79]
    assert insertion_sort([21, 15, 11, 45, -2, -11, 46]) == [-11, -2, 11, 15, 21, 45, 46]
    assert insertion_sort([-2, 0, 89, 11, 48, 79, 12]) == [-2, 0, 11, 12, 48, 79, 89]
    assert insertion_sort(['a', 'z', 'd', 'p', 'v', 'l', 'o', 'o']) == ['a', 'd', 'l', 'o', 'o', 'p', 'v', 'z']
    assert insertion_sort([73.568, 73.56, -45.03, 1.7, 0, 89.45]) == [-45.03, 0, 1.7, 73.56, 73.568, 89.45]

def test_heapify():
    array = [4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]
    heapify(array, len(array) // 2, len(array))
    assert array == [4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]

def test_heap_sort():
    array = [4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]
    assert heap_sort(array) == [1, 2, 4, 6, 7, 8, 8, 12, 14, 14, 22, 23, 27, 45, 56, 79]

def test_median_of_3():
    array = [4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]
    assert median_of_3(array, 0, ((len(array) - 0) // 2) + 1, len(array) - 1) == 12
    array = [13, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]
    assert median_of_3(array, 0, ((len(array) - 0) // 2) + 1, len(array) - 1) == 13
    array = [4, 2, 6, 8, 1, 7, 8, 22, 15, 14, 27, 79, 23, 45, 14, 16]
    assert median_of_3(array, 0, ((len(array) - 0) // 2) + 1, len(array) - 1) == 14

def test_partition():
    array = [4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]
    assert partition(array, 0, len(array), 12) == 8
    array = [21, 15, 11, 45, -2, -11, 46]
    assert partition(array, 0, len(array), 15) == 3
    array = ['a', 'z', 'd', 'p', 'v', 'l', 'o', 'o']
    assert partition(array, 0, len(array), 'p') == 5
    array = [6.2, -45.54, 8465.20, 758.56, -457.0, 0, 1, 2.879, 1.7, 11.7]
    assert partition(array, 0, len(array), 2.879) == 6

def test_sort():
    array = [4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]
    assert sort(array) == [1, 2, 4, 6, 7, 8, 8, 12, 14, 14, 22, 23, 27, 45, 56, 79]

def test_sort_empty():
    array = []
    assert sort(array) == []

def test_sort_single_element():
    array = [5]
    assert sort(array) == [5]