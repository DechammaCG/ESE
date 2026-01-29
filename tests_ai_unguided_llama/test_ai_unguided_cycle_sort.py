import pytest
from src.cycle_sort import *

def test_cycle_sort_empty_array():
    assert cycle_sort([]) == []

def test_cycle_sort_single_element_array():
    assert cycle_sort([5]) == [5]
    assert cycle_sort([-4]) == [-4]
    assert cycle_sort([0]) == [0]

def test_cycle_sort_two_element_array():
    assert cycle_sort([1, 2]) == [1, 2]
    assert cycle_sort([2, 1]) == [1, 2]
    assert cycle_sort([-2, -1]) == [-2, -1]
    assert cycle_sort([0, 5]) == [0, 5]

def test_cycle_sort_three_element_array():
    assert cycle_sort([3, 2, 1]) == [1, 2, 3]
    assert cycle_sort([1, 2, 3]) == [1, 2, 3]
    assert cycle_sort([-3, -2, -1]) == [-3, -2, -1]
    assert cycle_sort([5, 0, -4]) == [5, 0, -4]

def test_cycle_sort_four_element_array():
    assert cycle_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
    assert cycle_sort([-4, 20, 0, -50]) == [-50, -4, 0, 20]
    assert cycle_sort([-.1, -.2, 1.3, -.8]) == [-0.8, -0.2, -0.1, 1.3]

def test_cycle_sort_duplicates():
    assert cycle_sort([5, 2, 8, 6, 4]) == [2, 4, 5, 6, 8]
    assert cycle_sort([-10, -9, -8, -7, -6]) == [-10, -9, -8, -7, -6]

def test_cycle_sort_negative_numbers():
    assert cycle_sort([0, -1, -2, -3, -4]) == [-4, -3, -2, -1, 0]
    assert cycle_sort([-5, -6, -7, -8, -9]) == [-9, -8, -7, -6, -5]

def test_cycle_sort_zero():
    assert cycle_sort([0, 1, 0, 3, 2, 1]) == [1, 1, 2, 3, 0, 0]
    assert cycle_sort([-10, 0, -20, 15, 5, 25]) == [-25, 5, 15, 20, -10, 0]