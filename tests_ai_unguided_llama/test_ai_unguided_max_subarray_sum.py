from src.max_subarray_sum import *

def test_max_subarray_sum():
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray_sum([-10, -20, -30, -40, -50]) == -10
    assert max_subarray_sum([]) == 0

def test_max_subarray_sum_with_empty():
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4], True) == float('-inf')
    assert max_subarray_sum([-10, -20, -30, -40, -50], True) == float('-inf')

def test_max_subarray_sum_with_zero():
    assert max_subarray_sum([0]) == 0
    assert max_subarray_sum([0, 1]) == 1

def test_max_subarray_sum_with_negative():
    assert max_subarray_sum([-2, -1, -3]) == -1
    assert max_subarray_sum([-100, -200, -300]) == -100

def test_max_subarray_sum_with_float():
    assert round(max_subarray_sum([0.5, 0.3]), 10) == 0.5
    assert round(max_subarray_sum([0.1, 0.2]), 10) == 0.2

def test_max_subarray_sum_with_decimal():
    assert max_subarray_sum([-2.5, 1.7, -3.9]) == 1.7
    assert max_subarray_sum([-100.5, -200.8, -300.9]) == -100.5