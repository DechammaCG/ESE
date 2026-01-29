import pytest
from src.largest_divisible_subset import *

def test_largest_divisible_subset_empty():
    assert largest_divisible_subset([]) == []

def test_largest_divisible_subset_single_element():
    assert largest_divisible_subset([1]) == [1]

def test_largest_divisible_subset_two_elements():
    assert largest_divisible_subset([1, 2]) == [2]

def test_largest_divisible_subset_multiple_elements():
    assert largest_divisible_subset([1, 16, 7, 8, 4]) == [1, 16]

def test_largest_divisible_subset_repeating_numbers():
    assert largest_divisible_subset([1, 1, 16, 16, 7, 8, 4]) == [1, 16, 16]

def test_largest_divisible_subset_negative_numbers():
    with pytest.raises(ValueError):
        largest_divisible_subset([-1, 2])

def test_largest_divisible_subset_zero():
    with pytest.raises(ValueError):
        largest_divisible_subset([0, 2])

def test_largest_divisible_subset_empty_with_zeros():
    assert largest_divisible_subset([0]) == []

def test_largest_divisible_subset_multiple_zeros():
    assert largest_divisible_subset([0, 0, 16, 7, 8, 4]) == [16]

def test_largest_divisible_subset_zero_and_negative_numbers():
    with pytest.raises(ValueError):
        largest_divisible_subset([-1, -2])

def test_largest_divisible_subset_non_integer_numbers():
    with pytest.raises(TypeError):
        largest_divisible_subset([1.5, 2])

def test_largest_divisible_subset_with_duplicates():
    assert largest_divisible_subset([1, 16, 7, 8, 4, 1]) == [1, 16]