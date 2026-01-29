
import pytest
from src.strand_sort import strand_sort
from operator import lt, gt

# Test for an empty list to ensure the function returns an empty solution without crashing or returning non-empty lists.
def test_empty():
    assert strand_sort([]) == []

# Test sorting a simple ascending case with no reverse flag set and correct result expected.
def test_simple_ascending():
    arr = [4, 3, 5, 1, 2]
    solution = strand_sort(arr)
    assert sorted(solution) == solution, "Solution should be a sorted list in ascending order."
    
# Test sorting with reverse flag and verify if the descending result is correct.
def test_reverse():
    arr = [4, 3, 5, 1, 2]
    reversed_sorted = strand_sort(arr, True)
    assert list(reversed(sorted(arr))) == reversed_sorted, "Solution should be a sorted list in descending order."
    
# Test sorting with an already sorted array and verify the stability (no change).
def test_already_sorted():
    arr = [1, 2, 3, 4, 5]
    solution = strand_sort(arr)
    assert list(solution) == arr, "Solution should maintain sorted order."
    
# Test sorting with an already reverse-sorted array and verify the stability (no change).
def test_already_reverse_sorted():
    reversed_arr = [5, 4, 3, 2, 1]
    solution = strand_sort(reversed_arr)
    assert list(solution) == reversed_arr, "Solution should maintain reverse sorted order."
    
# Test sorting with negative numbers to ensure correct handling of all number ranges.
def test_negative_numbers():
    arr = [4, -3, 5, -1, 2]
    solution = strand_sort(arr)
    assert list(solution) == [-3, -1, 2, 4, 5], "Solution should maintain order for negative numbers."
    
# Test sorting with zero to ensure it is handled correctly.
def test_zero():
    arr = [0, -3, 5, -7, 2]
    solution = strand_sort(arr)
    assert list(solution) == [-7, -3, 0, 2, 5], "Solution should maintain order with zero."
    
# Test sorting a single-element array to ensure it is handled correctly.
def test_single_item():
    arr = [4]
    solution = strand_sort(arr)
    assert list(solution) == [4], "Solution should maintain order for one element."
    
# Test sorting with an all-positive or negative numbers array to check boundary conditions.
@pytest.mark.parametrize("input_list", [[1, 2, 3], [-5, -1, -4]])
def test_boundary_conditions(input_list):
    solution = strand_sort(input_list)
    assert list(solution) == sorted(input_list), "Boundary conditions should be handled correctly."
    
# Test sorting with mixed integers and floats to ensure correct handling. 
def test_mixed_types():
    arr = [4, -3.2, 5.1]
    solution = strand_sort(arr)
    assert list(solution) == sorted(arr), "Solution should maintain order for mixed integers and floats."
    
# Test sorting with a very large array to ensure the function can handle larger inputs without crashing or significant performance degradation. 
@pytest.mark.parametrize("input_list", [[i+1 for i in range(200)]]) # Large list of integers from 0 to 199.
def test_large_array(input_list):
    solution = strand_sort(inputs)
    assert sorted(solution) == solution, "Solution should maintain order for large inputs."
