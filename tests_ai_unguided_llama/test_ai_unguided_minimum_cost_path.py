import pytest
from src.minimum_cost_path import minimum_cost_path

def test_minimum_cost_path():
    matrix = [[1,2,3],[4,5,6],[7,8,9]]
    assert minimum_cost_path(matrix) == 30

def test_minimum_cost_path_single_element_matrix():
    matrix = [[10]]
    assert minimum_cost_path(matrix) == 10

def test_minimum_cost_path_vertical_matrix():
    matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
    assert minimum_cost_path(matrix) == 72

def test_minimum_cost_path_horizontal_matrix():
    matrix = [[1,2],[3,4],[5,6]]
    assert minimum_cost_path(matrix) == 12

def test_minimum_cost_path_edge_case_empty_matrix():
    with pytest.raises(IndexError):
        minimum_cost_path([])

def test_minimum_cost_path_edge_case_single_element_matrix_rowwise():
    matrix = [[10]]
    assert minimum_cost_path(matrix) == 10

def test_minimum_cost_path_edge_case_single_element_matrix_colwise():
    matrix = [[1],[2],[3]]
    assert minimum_cost_path(matrix) == 6