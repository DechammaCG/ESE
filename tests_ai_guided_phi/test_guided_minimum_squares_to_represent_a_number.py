import pytest
from src.minimum_squares_to_represent_a_number import minimum_squares_to_represent_a_number

class TestMinimumSquaresDoctests:
    def test_case_25(self):
        assert minimum_squares_to_represent_a_number(25) == 1

    def test_case_37(self):
        assert minimum_squares_to_represent_a_number(37) == 2

    def test_case_21(self):
        assert minimum_squares_to_represent_a_number(21) == 3

    def test_case_58(self):
        assert minimum_squares_to_represent_a_number(58) == 2

    def test_case_negative_one(self):
        with pytest.raises(ValueError, match="the value of input must not be a negative number"):
            minimum_squares_to_represent_a_number(-1)

    def test_case_zero(self):
        assert minimum_squares_to_represent_a_number(0) == 1

    def test_case_float_input(self):
        with pytest.raises(ValueError, match="the value of input must be a natural number"):
            minimum_squares_to_represent_a_number(12.34)