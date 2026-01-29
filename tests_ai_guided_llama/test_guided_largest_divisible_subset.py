from src.largest_divisible_subset import *

import pytest

def test_largest_divisible_subset():
    assert largest_divisible_subset([1, 16, 7, 8, 4]) == [16]
    assert largest_divisible_subset([1, 2, 3]) == []
    assert largest_divisible_subset([1, 2, 4, 6, 8]) == [1, 2, 4, 6, 8]

@pytest.mark.parametrize("test_data", [
    [1],
    [2],
    [5],
    [6],
    [7],
    [10]
])
def test_largest_divisible_subset_empty_or_single_element(test_data):
    assert largest_divisible_subset(test_data) == []

@pytest.mark.parametrize("test_data", [
    [1, 16, 7, 8, 4],
    [2, 3, 5, 6, 9],
    [10, 20, 30, 40, 50],
])
def test_largest_divisible_subset_multiple_elements(test_data):
    assert largest_divisible_subset(test_data) == []

@pytest.mark.parametrize("test_data", [
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
])
def test_largest_divisible_subset_longer_list(test_data):
    assert largest_divisible_subset(test_data) == []

@pytest.mark.parametrize("test_data", [
    [1, 16, 32, 64],
    [2, 4, 8, 16],
    [3, 9, 27, 81],
])
def test_largest_divisible_subset_multiple_subsets(test_data):
    assert largest_divisible_subset(test_data) == []

@pytest.mark.parametrize("test_data", [
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
])
def test_largest_divisible_subset_non_recursive(test_data):
    assert largest_divisible_subset(test_data) == []