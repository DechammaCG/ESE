import pytest
from src.ternary_search import lin_search, ite_ternary_search, rec_ternary_search

class TestTernarySearch:
    # lin_search doctests
    def test_lin_search_found(self):
        assert lin_search(0, 4, [4, 5, 6, 7], 7) == 3

    def test_lin_search_not_found_range(self):
        assert lin_search(0, 3, [4, 5, 6, 7], 7) == -1

    def test_lin_search_negative(self):
        assert lin_search(0, 2, [-18, 2], -18) == 0

    def test_lin_search_single(self):
        assert lin_search(0, 1, [5], 5) == 0

    # ite_ternary_search doctests
    def test_ite_found_middle(self):
        assert ite_ternary_search([0, 1, 2, 8, 45], 2) == 2

    def test_ite_not_found(self):
        assert ite_ternary_search([0, 1, 2, 8, 45], 3) == -1

    def test_ite_empty(self):
        assert ite_ternary_search([], 1) == -1

    # rec_ternary_search doctests
    def test_rec_found(self):
        assert rec_ternary_search(0, 4, [0, 1, 2, 8, 45], 2) == 2

    def test_rec_not_found(self):
        assert rec_ternary_search(0, 4, [0, 1, 2, 8, 45], 3) == -1

    def test_rec_empty(self):
        assert rec_ternary_search(0, 0, [], 1) == -1

    def test_rec_floats(self):
        assert rec_ternary_search(0, 3, [.1, .4, -.1], .1) == 0