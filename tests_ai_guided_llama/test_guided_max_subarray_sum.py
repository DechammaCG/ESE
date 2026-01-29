from src.max_subarray_sum import *

def test_max_subarray_sum_1():
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    assert max_subarray_sum(nums) == 6

def test_max_subarray_sum_2():
    nums = [0]
    assert max_subarray_sum(nums) == 0

def test_max_subarray_sum_3():
    nums = []
    assert max_subarray_sum(nums) == 0

def test_max_subarray_sum_empty_subarrays_allowed():
    nums = [-1, -1, -1]
    assert max_subarray_sum(nums, allow_empty_subarrays=True) == 1