import pytest
from src.double_linear_search import *

def test_double_linear_search_found_in_middle():
    assert double_linear_search([1, 5, 5, 10], 5) == 1

def test_double_linear_search_found_at_end():
    assert double_linear_search([1, 5, 5, 10], 100) == -1

def test_double_linear_search_not_found():
    assert double_linear_search([1, 2, 3, 4], 5) == -1

def test_double_linear_search_edge_case_empty_array():
    with pytest.raises(ZeroDivisionError):
        double_linear_search([], 1)

def test_double_linear_search_edge_case_single_element_array():
    assert double_linear_search([1, 10], 1) == 0
    assert double_linear_search([1, 10], 100) == -1

def test_double_linear_search_edge_case_start_index_out_of_bounds():
    with pytest.raises(IndexError):
        double_linear_search([1, 2, 3, 4], 5)

def test_double_linear_search_edge_case_end_index_out_of_bounds():
    with pytest.raises(IndexError):
        double_linear_search([1, 2, 3, 4], 100)