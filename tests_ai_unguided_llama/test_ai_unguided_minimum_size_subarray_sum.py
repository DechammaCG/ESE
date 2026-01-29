import pytest
from src.minimum_size_subarray_sum import *

def test_minimum_subarray_sum_empty_array():
    assert minimum_subarray_sum(10, []) == 0

def test_minimum_subarray_sum_single_element():
    assert minimum_subarray_sum(10, [5]) == 1

def test_minimum_subarray_sum_zero_target():
    assert minimum_subarray_sum(0, [1, 2, 3]) == 0

def test_minimum_subarray_sum_non_integer_input():
    with pytest.raises(ValueError):
        minimum_subarray_sum(10, 'a')

def test_minimum_subarray_sum_none_input():
    with pytest.raises(ValueError):
        minimum_subarray_sum(10, None)

def test_minimum_subarray_sum_target_larger_than_max_sum():
    assert minimum_subarray_sum(1000000, [1, 2, 3]) == 3

def test_minimum_subarray_sum_all_positive_numbers():
    assert minimum_subarray_sum(50, [5, 5, 5, 5]) == 1

def test_minimum_subarray_sum_all_negative_numbers():
    assert minimum_subarray_sum(-10, [-1, -2, -3, -4]) == 1

def test_minimum_subarray_sum_mixed_numbers():
    assert minimum_subarray_sum(0, [5, -2, 8, 12]) == 1

def test_minimum_subarray_sum_large_target():
    assert minimum_subarray_sum(10000000, [1, 2, 3, 4, 5]) == 1