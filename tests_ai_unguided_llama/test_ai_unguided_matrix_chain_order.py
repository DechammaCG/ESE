from src.matrix_chain_order import *

def test_matrix_chain_order():
    array = [30, 35, 15, 5, 10, 20, 25]
    n = len(array)

    matrix, sol = matrix_chain_order(array)
    assert isinstance(matrix, list) and isinstance(sol, list), "Matrix and Solution should be lists"
    
    for row in matrix:
        assert all(isinstance(i, int) for i in row), "All elements of the matrix should be integers"
        
    for row in sol:
        assert all(isinstance(i, int) for i in row), "All elements of the solution should be integers"
        
def test_print_optimal_solution():
    optimal_solution = [[1, 2], [3]]
    
    print = io.StringIO()
    print_optimal_solution(optimal_solution, 1, 2)
    
    output = print.getvalue().strip()
    assert output == "A(1)A(2)", "Optimal solution should be 'A(1)A(2)'"

def test_main():
    array = [30, 35, 15, 5, 10, 20, 25]
    
    matrix, sol = matrix_chain_order(array)
    assert isinstance(matrix, list) and isinstance(sol, list), "Matrix and Solution should be lists"
    
    print_optimal_solution(sol, 1, len(array) - 1)

def test_matrix_chain_order_edge_case():
    array = [0, 2]
    n = len(array)

    matrix, sol = matrix_chain_order(array)
    assert isinstance(matrix, list) and isinstance(sol, list), "Matrix and Solution should be lists"
    
    for row in matrix:
        assert all(isinstance(i, int) for i in row), "All elements of the matrix should be integers"
        
    for row in sol:
        assert all(isinstance(i, int) for i in row), "All elements of the solution should be integers"

def test_matrix_chain_order_invalid_input():
    array = [30, 'a', 15, 5, 10, 20, 25]
    n = len(array)

    try:
        matrix, sol = matrix_chain_order(array)
        assert False, "Expected ValueError"
    except ValueError:
        pass

def test_matrix_chain_order_empty_array():
    array = []
    n = len(array)

    try:
        matrix, sol = matrix_chain_order(array)
        assert False, "Expected IndexError"
    except IndexError:
        pass