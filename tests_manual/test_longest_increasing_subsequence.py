import pytest
from src.longest_increasing_subsequence import longest_subsequence

class TestLongestIncreasingSubsequence:
    def test_case_1(self):
        assert longest_subsequence([10, 22, 9, 33, 21, 50, 41, 60, 80]) == [10, 22, 33, 41, 60, 80]

    def test_case_2(self):
        assert longest_subsequence([4, 8, 7, 5, 1, 12, 2, 3, 9]) == [1, 2, 3, 9]

    def test_case_3(self):
        assert longest_subsequence([28, 26, 12, 23, 35, 39]) == [12, 23, 35, 39]

    def test_case_4(self):
        assert longest_subsequence([9, 8, 7, 6, 5, 7]) == [5, 7]

    def test_case_5(self):
        assert longest_subsequence([1, 1, 1]) == [1, 1, 1]

    def test_case_empty(self):
        assert longest_subsequence([]) == []