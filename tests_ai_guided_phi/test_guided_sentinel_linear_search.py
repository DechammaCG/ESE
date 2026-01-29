import pytest
from src.sentinel_linear_search import sentinel_linear_search

class TestSentinelLinearSearch:
    def test_search_first(self):
        assert sentinel_linear_search([0, 5, 7, 10, 15], 0) == 0

    def test_search_last(self):
        assert sentinel_linear_search([0, 5, 7, 10, 15], 15) == 4

    def test_search_middle(self):
        assert sentinel_linear_search([0, 5, 7, 10, 15], 5) == 1

    def test_search_not_found(self):
        assert sentinel_linear_search([0, 5, 7, 10, 15], 6) is None