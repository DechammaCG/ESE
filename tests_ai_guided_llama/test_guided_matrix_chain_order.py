from src.matrix_chain_order import *

def test_matrix_chain_order():
    array = [30, 35, 15, 5, 10, 20, 25]
    assert matrix_chain_order(array) == (matrix, optimal_solution)

def test_optimal_solution():
    array = [1, 3, 13, 15, 16, 17, 19, 20, 21, 23, 24, 25, 28, 29, 30, 31, 34, 39, 40, 42, 43, 44, 45, 48, 54, 55, 57, 59, 60, 63, 64]
    matrix, optimal_solution = matrix_chain_order(array)
    assert len(optimal_solution) == len(matrix)

def test_optimal_solution_length():
    array = [1, 3, 13, 15, 16, 17, 19, 20, 21, 23, 24, 25, 28, 29, 30, 31, 34, 39, 40, 42, 43, 44, 45, 48, 54, 55, 57, 59, 60, 63, 64]
    matrix, optimal_solution = matrix_chain_order(array)
    assert all(len(sol) == len(matrix[i]) for i,sol in enumerate(optimal_solution))

def test_optimal_solution_output():
    array = [1, 3, 13, 15, 16, 17, 19, 20, 21, 23, 24, 25, 28, 29, 30, 31, 34, 39, 40, 42, 43, 44, 45, 48, 54, 55, 57, 59, 60, 63, 64]
    matrix, optimal_solution = matrix_chain_order(array)
    result = ""
    for i in range(len(array)):
        sol = optimal_solution[i][i]
        result += "(" + str(sol) + ")"
    assert "(".join(result.split("(")) == optimal_solution[0][0]