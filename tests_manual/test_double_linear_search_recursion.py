import pytest
from src.double_linear_search_recursion import search

class TestDoubleLinearSearch:
    def test_range_search(self):
        assert search(list(range(0, 11)), 5) == 5

    def test_found_middle(self):
        assert search([1, 2, 4, 5, 3], 4) == 2

    def test_not_found(self):
        assert search([1, 2, 4, 5, 3], 6) == -1

    def test_single_element(self):
        assert search([5], 5) == 0

    def test_empty(self):
        assert search([], 1) == -1