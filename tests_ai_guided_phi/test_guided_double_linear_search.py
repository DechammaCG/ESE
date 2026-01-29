import pytest
from src.double_linear_search import double_linear_search

def test_search_found_start():
    assert double_linear_search([1, 5, 5, 10], 1) == 0

def test_search_found_end():
    assert double_linear_search([1, 5, 5, 10], 10) == 3

def test_search_found_middle():
    # It returns the first index it encounters from either side
    assert double_linear_search([1, 5, 5, 10], 5) == 1

def test_search_not_found():
    assert double_linear_search([1, 5, 5, 10], 100) == -1