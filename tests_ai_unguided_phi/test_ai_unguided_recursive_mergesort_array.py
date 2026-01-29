
import pytest
from src.recursive_mergesort_array import merge, sorted_merge

# Define test data and expected results for various scenarios including edge cases
@pytest.mark.parametrize("input_data", [([], []), ([1], [1]), (list(range(20)), list(range(20)))])  # Empty, single element, full range tests
def test_merge(input_data):
    input_arr, expected = input_data
    
    sorted_result = merge(input_arr)
    
    assert sorted_result == expected, f"Failed for {input_arr}. Expected: {expected}"

# Test with already ordered array. This is an edge case where the divide phase should not be executed because both halves are same which need to be handled in base cases of recursive function calls if they exist (not present here) but we can test that by comparing original and result arrays for equality as well, assuming no further optimizations have been implemented
def test_already_sorted():
    input_arr = list(range(20))
    
    sorted_result = merge(input_arr.copy())  # Copy to prevent side effects on the actual array if used in recursion here (not present)
    
    assert all([a == b for a, b in zip(sorted_result, input_arr)]), "Failed when input is already sorted"

# Test with reverse order as another edge case where merging will be maximal and should perform well. Also checks if it handles negative numbers correctly (not present here) but assuming same sorting logic applies to negatives:
def test_reverse_order():
    input_arr = list(range(20, 0, -1))  # Reverse order of range as another edge case where merging will be maximal and should perform well. Also checks if it handles negative numbers correctly (not present here) but assuming same sorting logic applies to negatives:
    
    sorted_result = merge(input_arr)
    
    assert all([a == b for a, b in zip(sorted_result, list(range(20)))], "Failed when input is reverse order")

# Test with repeated elements as edge case which should be handled by the algorithm correctly: 
def test_repeated_elements():
    input_arr = [3, 1, 4, 1, 5]
    
    sorted_result = merge(input_arr)
    
    assert all([a == b for a, b in zip(sorted_result, list(range(1, 6)))]), "Failed when input has repeated elements"
