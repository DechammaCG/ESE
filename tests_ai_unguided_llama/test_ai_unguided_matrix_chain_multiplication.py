import pytest
from src.matrix_chain_multiplication import matrix_chain_multiply, matrix_chain_order

def test_matrix_chain_multiply():
    assert matrix_chain_multiply([40, 20, 30, 10, 30]) == 26000

def test_matrix_chain_multiply_edge_case_empty_list():
    with pytest.raises(IndexError):
        matrix_chain_multiply([])

def test_matrix_chain_multiply_edge_case_single_element_list():
    assert matrix_chain_multiply([1]) == 0

def test_matrix_chain_order():
    assert matrix_chain_order([40, 20, 30, 10, 30]) == 26000

def test_matrix_chain_order_edge_case_empty_list():
    with pytest.raises(IndexError):
        matrix_chain_order([])

def test_matrix_chain_order_edge_case_single_element_list():
    assert matrix_chain_order([1]) == 0

def test_matrix_chain_multiply_invalid_input_type():
    with pytest.raises(TypeError):
        matrix_chain_multiply("Invalid input")

def test_matrix_chain_order_invalid_input_type():
    with pytest.raises(TypeError):
        matrix_chain_order("Invalid input")