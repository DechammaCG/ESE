import pytest
from src.double_linear_search_recursion import search as double_linear_search

class TestDoubleLinearSearch:
    def test_range_search(self):
        assert double_linear_search([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 4

    def test_found_middle(self):
        assert double_linear_search([1, 2, 4, 5, 3], 4) == 2

    def test_not_found_first(self):
        assert double_linear_search([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], -1) == -1

    def test_not_found_middle(self):
        assert double_linear_search([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 6) == -1

    def test_single_element(self):
        assert double_linear_search([5], 5) == 0

    def test_empty(self):
        assert double_linear_search([], 1) == -1