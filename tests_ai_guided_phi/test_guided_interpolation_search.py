import pytest
from src.interpolation_search import interpolation_search, interpolation_search_by_recursion

class TestInterpolationSearch:
    # Iterative
    def test_ite_found_low(self):
        assert interpolation_search([1, 2, 3, 4, 5], 2) == 1

    def test_ite_found_high(self):
        assert interpolation_search([1, 2, 3, 4, 5], 4) == 3

    def test_ite_not_found_high(self):
        assert interpolation_search([1, 2, 3, 4, 5], 6) is None

    def test_ite_empty(self):
        assert interpolation_search([], 1) is None

    def test_ite_single(self):
        assert interpolation_search([100], 100) == 0

    def test_ite_not_found_low(self):
        assert interpolation_search([1, 2, 3, 4, 5], 0) is None

    # Recursion
    def test_rec_found_first(self):
        assert interpolation_search_by_recursion([0, 5, 7, 10, 15], 0) == 0

    def test_rec_found_last(self):
        assert interpolation_search_by_recursion([0, 5, 7, 10, 15], 15) == 4

    def test_rec_found_middle(self):
        assert interpolation_search_by_recursion([0, 5, 7, 10, 15], 5) == 1

    def test_rec_not_found_large(self):
        assert interpolation_search_by_recursion([0, 5, 7, 10, 15], 100) is None

    def test_rec_duplicate_not_found(self):
        assert interpolation_search_by_recursion([5, 5, 5, 5, 5], 3) is None