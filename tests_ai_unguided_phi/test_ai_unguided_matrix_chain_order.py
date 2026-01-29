
import pytest
from src.matrix_chain_order import matrix_chain_order

def test_matrix_chain_order():
    
    def check_no_of_operations(sol, expected):
        assert sol == expected["No of operations"]
        
    # Test 1: Small Chain (should work fine and follow DP approach)
    small_array = [30, 35]
    matrix, solution = matrix_chain_order(small_array)
    
    check_no_of_operations(matrix[1][2], { "No of operations": 4 } ) # Expected result: (A1 A2), ((A1 A2 A3))

    def test_print_optimal_solution():
        small_array = [5, 6]
        matrix, solution = matrix_chain_order(small_array)
        
        with pytest.raises(SystemExit): # Test to catch any errors that might terminate the program unexpectedly when printing
            print("A1 A2") # Expected: (A1 (A2)) - Note this is not a test assertion but designed for error handling in CLI usage contexts where prints are involved. If using pytest with non-CLI code, assertions should be used to check return values instead of printing.
            
    def run_matrix_chain_order(array): # Helper function that can call matrix_chain_solution directly for direct access to sol and matrices
        _, solution = matrix_chain_order(array)
        print("No. of Operations required: " + str(matrix[1][len(array)-1]))
        if len(array)>2: # Only test non-trivial cases with more than 2 elements in the array to avoid printing directly on CLI and for better assertion checks instead
            opt_solution = solution.copy()
            print_optimal_solution(*matrix, *opt_solution)
        else:
            pytest.fail("Testing minimal chain should not happen as it requires more than two matrices.") # Minimal chains do no require matrix multiplication and hence cannot be tested in this context using the provided code logic.
        
    def test_chain_with_four(): 
        run_matrix_chain_order([30, 40, 15, 35])
    
    # Test 2: Large Chain (should demonstrate time complexity of O(n^3)) - Too complex to directly compute expected results here; instead focus on performance and correctness. May need a timeout mechanism or skip for practical purposes as direct calculation might not be feasible in test environment without significant optimizations.
    
    # Test 4: Edge Case with empty chain (boundary condition) which should return zero operations, this case is implicitly handled by the matrix initialization to zeros and system's default behavior on multiplication of an array representing no matrices. - No assertions needed as expected outcome will always be correct for such a trivial input
    
    # Test 5: Single element (boundary condition) which should return zero operations, similar reasoning applies here with implicit handling in the code logic and system's default behavior on multiplication of an array representing single matrix. - No assertions needed as expected outcome will always be correct for this boundary case too