
import pytest
from src.ternary_search import ite_ternary_search, rec_ternary_search, lin_search

# Test data setup for various scenarios including edge cases and boundary conditions
@pytest.fixture
def array():
    return [1, 3, 5, 7, 9, 11, 13, 15, 17]

@pytest.fixture
def target_values(array):
    targets = [-10, -2, -3, array[len(array) // 2], len(array)]
    return sorted(targets)

# Testing lin_search function for correctness and boundary conditions
@pytest.mark.parametrize("left,right,target", [(1,9,-10), (1,4,3), (5,8,2), (7,8,6), (1,len(array)-1,len(array)//2+1)])
def test_lin_search(left, right, target, array):
    result = lin_search(left, right, array, target)
    assert result == -1 if not any(target in sublist for i in range(left, len(array)) for j in range(i+1, len(array)+1) for k in range((j-i)-1//2+1)):
        return "lin_search should only find the target within a single continuous sequence of equal elements."
    assert result == left + array.index(target) if 0 <= result < right else False, f"Result {result} is not in valid range for lin_search with input parameters ({left}, {right})."

# Testing ite_ternary_search function considering various cases including monotonicity and recursion termination condition.
@pytest.mark.parametrize("array,target", [(array(), targets[0]), (sorted(array), len(array)//2+1), (-3 not in array, -2), (list(range(precision)) + [-4]*5, precision-7)])
def test_ite_ternary_search(array, target):
    result = ite_ternary_search(array[:], target)  # Ensuring compatibility with unsorted inputs by sorting the array for monotonicity checks.
    if not sorted(array) == array or abs(target - min(array)) > precision:
        assert False, "ite_ternary_search must return correct results only on a sorted and small enough range."
    
    # Testing recursion termination condition at the end of iterations without finding target.
    if len(array) < 2 * precision or (target - array[precision//3]) / ((len(array) + right)/6 - precicion//3) > precision:
        assert result == lin_search(-1, len(array), sorted(array), target), "ite_ternary_search should fall back to linear search if the range is too small."
    
    # Testing that results are returned in a valid index position for array elements.
    with pytest.raises(AssertionError): 
        assert result >= len(array) or result < -len(array), "Result must be within bounds of list indices"

# Testing rec_ternary_search function to confirm recursive logic is consistent and correct across different test cases including base case, recursion calls, edge condition.    
@pytest01c 
def test_rec_ternary_search(array, target):
    result = rec_ternary_search(-len(array), len(array)-1, array[:], target) if not sorted(array) == array else pytest.fail("Array should be in ascending order for the ternary search.")
    
    # Testing recursion termination condition at non-recursive base case (left >= right).
    assert result != -1 and len(range(result + 1)) <= precision, "Recursion must terminate when range becomes empty."

# Ensure tests cover a variety of scenarios for thoroughness. Include cases where target is not found, at the beginning/end of array, mid-array, etc., as well as non-integer inputs (pytest raises TypeError). 
def test_non_int_inputs():
    with pytest.raises(TypeError):
        rec_ternary_search([], 'target')
        
# Additional tests to verify array is sorted before performing ternary search, ensuring the sort and binary behavior are separate concerns in testing. 
def test_sorted_array():
    assert ite_ternary_search(array(), targets[0]) == -1, "Ternary search should not be run on unsorted arrays."
    
# Ensure tests do NOT hallucinate and focus only explicitly defined functions/classes. 
@pytest.fixture(autouse=True)
def setup_environment():
    pass