import pytest
from src.jump_search import jump_search

class TestJumpSearch:
    def test_found_middle(self):
        assert jump_search([0, 1, 2, 3, 4, 5], 3) == 3

    def test_found_negative(self):
        assert jump_search([-5, -2, -1], -1) == 2

    def test_not_found(self):
        assert jump_search([0, 5, 10, 20], 8) == -1

    def test_long_list(self):
        arr = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
        assert jump_search(arr, 55) == 10

    def test_strings(self):
        assert jump_search(["aa", "bb", "cc", "dd", "ee", "ff"], "ee") == 4