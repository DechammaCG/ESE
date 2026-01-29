from src.minimum_size_subarray_sum import minimum_subarray_sum
import sys


def test_minimum_subarray_sum():
    assert minimum_subarray_sum(0, []) == 0
    assert minimum_subarray_sum(2, [1, 1]) == 0
    assert minimum_subarray_sum(4, [1, 1, 1, 1]) == 2
    assert minimum_subarray_sum(12, [9, 5, 7, 6, 10]) == 3
    assert minimum_subarray_sum(14, [1, 2, 3, 4, 5]) == 1
    assert minimum_subarray_sum(18, [10000, -5000, 0]) == 0