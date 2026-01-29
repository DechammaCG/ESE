import pytest
from src.median_of_medians import median_of_five, median_of_medians, quick_select

class TestMedianOfMedians:
    # median_of_five doctests
    def test_m5_case_1(self):
        assert median_of_five([2, 4, 5, 7, 899]) == 5

    def test_m5_case_2(self):
        assert median_of_five([5, 7, 899, 54, 32]) == 32

    def test_m5_case_3(self):
        assert median_of_five([5, 4, 3, 2]) == 4

    def test_m5_case_4(self):
        assert median_of_five([3, 5, 7, 10, 2]) == 5

    # median_of_medians doctests
    def test_mom_case_1(self):
        assert median_of_medians([2, 4, 5, 7, 899, 54, 32]) == 54

    # quick_select doctests
    def test_qs_case_1(self):
        assert quick_select([2, 4, 5, 7, 899, 54, 32], 5) == 32

    def test_qs_case_2(self):
        assert quick_select([2, 4, 5, 7, 899, 54, 32], 1) == 2

    def test_qs_case_3(self):
        assert quick_select([5, 4, 3, 2], 2) == 3

    def test_qs_case_4(self):
        assert quick_select([3, 5, 7, 10, 2, 12], 3) == 5