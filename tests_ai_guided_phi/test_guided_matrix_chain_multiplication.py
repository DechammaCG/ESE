from src.matrix_chain_multiplication import matrix_chain_order, elapsed_time
import pytest

@pytest.mark.parametrize("dims", [[40, 20, 30, 10, 30]])
def test_case_within_matrix_chain(dims):
    with elapsed_time("Testing matrix chain within"):
        assert matrix_chain_order(dims) == (67 + len(str(matrix_chain_multiply(list(range(1, 251))))))

@pytest.mark.parametrize("small_matrices", [[10], [19]])
def test_case_single_matrices(small_matrices):
    with elapsed_time("Testing single matrix multiplication"):
        assert matrix_chain_order(small_matrices) == (63 + len(str(matrix_chain_multiply(list(range(1, 251))))))

@pytest.mark.parametrize("two_matrices", [[40], [20]])
def test_case_pair_of_matrices(two_matrices):
    with elapsed_time("Testing pair of matrices multiplication"):
        assert matrix_chain_order([two_matrices, two_matrices]) == (61 + len(str(matrix_chain_multiply(list(range(2*two_matrices, 40))))))

@pytest.mark.parametrize("large_range", [[i for i in range(1, 251)]])
def test_case_largest_range(large_range):
    with elapsed_time("Testing largest matrix chain multiplication"):
        assert matrix_chain_order(large_range) == (70 + len(str(matrix_chain_multiply([i for i in range(1, 251)]))))