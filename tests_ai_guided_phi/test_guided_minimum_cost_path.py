import pytest
from src.minimum_cost_path import minimum_cost_path

class TestMinimumCostPathDoctests:
    def test_case_small_matrix(self):
        assert minimum_cost_path([[2, 1], [3, 1], [4, 2]]) == 6

    def test_case_square_matrix(self):
        assert minimum_cost_path([[2, 1, 4], [2, 1, 3], [3, 2, 1]]) == 7