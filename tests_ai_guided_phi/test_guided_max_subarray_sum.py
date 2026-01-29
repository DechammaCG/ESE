import pytest
from src.max_subarray_sum import max_subarray_sum

class TestMaxSubarraySumDoctests:
    def test_case_all_positive(self):
        assert max_subarray_sum([2, 8, 9]) == 19

    def test_case_zeros(self):
        assert max_subarray_sum([0, 0]) == 0

    def test_case_floats(self):
        assert max_subarray_sum([-1.0, 0.0, 1.0]) == 1.0

    def test_case_positive_with_negative(self):
        assert max_subarray_sum([1, 2, 3, 4, -2]) == 10

    def test_case_standard_kadane(self):
        assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6

    def test_case_mixed(self):
        assert max_subarray_sum([2, 3, -9, 8, -2]) == 8

    def test_case_all_negative(self):
        assert max_subarray_sum([-2, -3, -1, -4, -6]) == -1

    def test_case_all_negative_allow_empty(self):
        assert max_subarray_sum([-2, -3, -1, -4, -6], allow_empty_subarrays=True) == 0

    def test_case_empty_list(self):
        assert max_subarray_sum([]) == 0