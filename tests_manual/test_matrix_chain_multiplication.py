import pytest
from src.matrix_chain_multiplication import matrix_chain_order

class TestMatrixChainMultiplicationDoctests:
    def test_case_1(self):
        assert matrix_chain_order([1, 2, 3, 4, 3]) == 30

    def test_case_single(self):
        assert matrix_chain_order([10]) == 0

    def test_case_pair(self):
        assert matrix_chain_order([10, 20]) == 0

    def test_case_three(self):
        assert matrix_chain_order([19, 2, 19]) == 722

    def test_case_range(self):
        assert matrix_chain_order(list(range(1, 100))) == 323398