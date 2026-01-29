import pytest
from src.circle_sort import *

def test_circle_sort_empty_list():
    assert circle_sort([]) == []

def test_circle_sort_single_element_list():
    assert circle_sort([5]) == [5]

def test_circle_sort_unsorted_list():
    assert sorted(circle_sort([5, 4, 3, 2, 1])) == sorted([1, 2, 3, 4, 5])

def test_circle_sort_negative_numbers():
    assert sorted(circle_sort([-5, -4, -3, -2, -1])) == sorted([-5, -4, -3, -2, -1])

def test_circle_sort_duplicates_list():
    assert sorted(circle_sort([5, 5, 3, 2, 2])) == sorted([2, 2, 3, 5, 5])

def test_circle_sort_large_list():
    import random
    large_list = [random.randint(0, 100) for _ in range(20)]
    assert sorted(circle_sort(large_list)) == sorted(sorted(large_list))

def test_circle_sort_reverse_sorted_list():
    assert sorted(circle_sort([10, 9, 8, 7, 6])) == sorted([6, 7, 8, 9, 10])

def test_circle_sort_duplicate_duplicates_list():
    assert sorted(circle_sort([5, 5, 3, 2, 2, 2, 2])) == sorted([2, 2, 2, 2, 3, 5, 5])

def test_circle_sort_not_sorted_list():
    assert sorted(circle_sort([-10, -9, -8, -7, -6])) == sorted([-10, -9, -8, -7, -6])

