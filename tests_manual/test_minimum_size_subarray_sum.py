import pytest
from src.minimum_size_subarray_sum import minimum_subarray_sum

class TestMinimumSubarraySumDoctests:
    def test_case_standard(self):
        assert minimum_subarray_sum(7, [2, 3, 1, 2, 4, 3]) == 2

    def test_case_negatives(self):
        assert minimum_subarray_sum(7, [2, 3, -1, 2, 4, -3]) == 4

    def test_case_no_solution(self):
        assert minimum_subarray_sum(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0

    def test_case_target_ten(self):
        assert minimum_subarray_sum(10, [1, 2, 3, 4, 5, 6, 7]) == 2

    def test_case_single_element_match(self):
        assert minimum_subarray_sum(5, [1, 1, 1, 1, 1, 5]) == 1

    def test_case_empty_zero_target(self):
        assert minimum_subarray_sum(0, []) == 0

    def test_case_non_empty_zero_target(self):
        assert minimum_subarray_sum(0, [1, 2, 3]) == 1

    def test_case_large_values(self):
        assert minimum_subarray_sum(10, [10, 20, 30]) == 1

    def test_case_late_match(self):
        assert minimum_subarray_sum(7, [1, 1, 1, 1, 1, 1, 10]) == 1

    def test_case_empty_positive_target(self):
        assert minimum_subarray_sum(6, []) == 0

    def test_case_small_list(self):
        assert minimum_subarray_sum(2, [1, 2, 3]) == 1

    def test_case_negative_target_empty(self):
        assert minimum_subarray_sum(-6, []) == 0

    def test_case_negative_target_list(self):
        assert minimum_subarray_sum(-6, [3, 4, 5]) == 1

    def test_case_none_input(self):
        assert minimum_subarray_sum(8, None) == 0

    def test_case_invalid_type(self):
        with pytest.raises(ValueError, match="numbers must be an iterable of integers"):
            minimum_subarray_sum(2, "ABC")