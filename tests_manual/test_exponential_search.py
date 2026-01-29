import pytest
from src.exponential_search import binary_search_by_recursion, exponential_search

class TestExponentialSearch:
    # binary_search_by_recursion doctests
    def test_bin_rec_first(self):
        assert binary_search_by_recursion([0, 5, 7, 10, 15], 0, 0, 4) == 0

    def test_bin_rec_last(self):
        assert binary_search_by_recursion([0, 5, 7, 10, 15], 15, 0, 4) == 4

    def test_bin_rec_middle(self):
        assert binary_search_by_recursion([0, 5, 7, 10, 15], 5, 0, 4) == 1

    # exponential_search doctests
    def test_exp_first(self):
        assert exponential_search([0, 5, 7, 10, 15], 0) == 0

    def test_exp_last(self):
        assert exponential_search([0, 5, 7, 10, 15], 15) == 4

    def test_exp_middle(self):
        assert exponential_search([0, 5, 7, 10, 15], 5) == 1

    def test_exp_not_found(self):
        assert exponential_search([0, 5, 7, 10, 15], 6) == -1