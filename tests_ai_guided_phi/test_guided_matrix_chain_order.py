import pytest
from src.matrix_chain_order import matrix_chain_order

class TestMatrixChainOrderDoctests:
    def test_case_simple_chain(self):
        expected_matrix = [[0, 0, 0], [0, 0, 1500], [0, 0, 0]]
        expected_sol = [[0, 0, 0], [0, 0, 1], [0, 0, 0]]
        result_matrix, result_sol = matrix_chain_order([10, 30, 5])
        assert result_matrix == expected_matrix
        assert result_sol == expected_sol