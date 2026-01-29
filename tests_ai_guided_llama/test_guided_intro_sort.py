from src.intro_sort import *
import math
import pytest

def test_sort():
    array = [4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]
    expected = [1, 2, 4, 6, 7, 8, 8, 12, 14, 14, 22, 23, 27, 45, 56, 79]
    assert sort(array) == expected

def test_sort_with_negative_numbers():
    array = [-1, -5, -3, -13, -44]
    expected = [-44, -13, -5, -3, -1]
    assert sort(array) == expected

def test_sort_empty_list():
    array = []
    expected = []
    assert sort(array) == expected

def test_sort_single_element_list():
    array = [5]
    expected = [5]
    assert sort(array) == expected

def test_sort_unsorted_numbers():
    array = [1.7, 1.0, 3.3, 2.1, 0.3]
    expected = [0.3, 1.0, 1.7, 2.1, 3.3]
    assert sort(array) == expected

def test_sort_letters():
    array = ['d', 'a', 'b', 'e', 'c']
    expected = ['a', 'b', 'c', 'd', 'e']
    assert sort(array) == expected

def test_large_numbers():
    array = [73.568, 73.56, -45.03, 1.7, 0, 89.45]
    expected = [-45.03, 0, 1.7, 73.56, 73.568, 89.45]
    assert sort(array) == expected

def test_large_numbers_with_duplicates():
    array = [21, 15, 11, 45, -2, -11, 46]
    expected = [-11, -2, 11, 15, 21, 45, 46]
    assert sort(array) == expected

def test_large_numbers_with_duplicates_and_negative():
    array = ['b', 'd', 'e', 'f', 'g', 'p', 'x', 'z', 'b', 's', 'e', 'u', 'v']
    expected = ['b', 'b', 'd', 'e', 'e', 'f', 'g', 'p', 's', 'u', 'v', 'x', 'z']
    assert sort(array) == expected

def test_heapsort_with_duplicates():
    array = [4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]
    assert heap_sort(array) == expected

def test_heapsort_with_negative_numbers():
    array = [-69, -11, -2, 0, 0, 87, 45, -44, 78, 12, 10, 103, 89, 52]
    assert heap_sort(array) == expected