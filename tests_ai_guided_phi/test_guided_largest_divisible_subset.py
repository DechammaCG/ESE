import pytest
from src.largest_divisible_subset import largest_divisible_subset

class TestLargestDivisibleSubset:
    def test_mixed_sequence(self):
        assert largest_divisible_subset([1, 16, 7, 8, 4]) == [16, 8, 4, 1]

    def test_small_sequence(self):
        assert largest_divisible_subset([1, 2, 3]) == [2, 1]

    def test_negative_numbers(self):
        assert largest_divisible_subset([-1, -2, -3]) == [-3]

    def test_power_of_two(self):
        assert largest_divisible_subset([1, 2, 4, 8]) == [8, 4, 2, 1]

    def test_tuple_input(self):
        assert largest_divisible_subset((1, 2, 4, 8)) == [8, 4, 2, 1]

    def test_all_ones(self):
        assert largest_divisible_subset([1, 1, 1]) == [1, 1, 1]

    def test_all_zeros(self):
        assert largest_divisible_subset([0, 0, 0]) == [0, 0, 0]

    def test_all_negative_ones(self):
        assert largest_divisible_subset([-1, -1, -1]) == [-1, -1, -1]

    def test_empty_list(self):
        assert largest_divisible_subset([]) == []