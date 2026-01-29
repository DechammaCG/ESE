import pytest
from src.iterating_through_submasks import list_of_submasks

class TestSubmasksDoctests:
    def test_case_15(self):
        assert list_of_submasks(15) == [15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

    def test_case_13(self):
        assert list_of_submasks(13) == [13, 12, 9, 8, 5, 4, 1]

    def test_case_negative(self):
        with pytest.raises(AssertionError, match="mask needs to be positive integer, your input -7"):
            list_of_submasks(-7)

    def test_case_zero(self):
        with pytest.raises(AssertionError, match="mask needs to be positive integer, your input 0"):
            list_of_submasks(0)