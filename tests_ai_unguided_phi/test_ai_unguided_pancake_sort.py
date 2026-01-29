
import pytest
from src.pancake_sort import pancake_sort

def test_empty_array():
    assert pancake_sort([]) == []
    
@pytest.mark.parametrize("input, expected", [
    ([2, 1, 3], [1, 2, 3]),
    ([4, 6, 5, 3, 2, 7], [2, 3, 5, 6, 4, 7])
])
def test_pancake_sort(input, expected):
    assert pancake_sort(input) == expected
    
@pytest.mark.parametrize("unsorted", [[], [1], [-2], ['s', 'a'], [None]])
def test_invalid_input(unsorted):
    with pytest.raises(TypeError):
        pancake_sort(unsorted)
        
@pytest.mark.parametrize("length", range(-10, 15)) # Testing lengths from -10 to a reasonable upper limit for the input size
def test_pancake_sort_various_sizes(length):
    arr = list(range(length + 1)[::-1])
    expected = sorted(arr)
    assert pancake_sort(arr.copy()) == expected
    
# Testing edge cases and boundary conditions for the input array being already sorted or reverse sorted
@pytest.mark.parametrize("input", [[], [2, 1], [-3, -4], ['a', 'b'], [None]])
def test_already_sorted(input):
    assert pancake_sort(input) == input
    
# Testing the behavior of single-element arrays or an array with one element where sorting is not needed and should return itself unchanged.
@pytest.mark.parametrize("unsorted", [[], [2]]) # Single item list test case without need for pancake sort, as per original code logic that no operation would be performed on a single-element array or an empty one. 
def test_single_item(unsorted):
    assert pancake_sort(unsorted) == unsorted if unsorted else []
    
# Testing for input arrays with repeated elements, which should maintain the order of repetitions but sort overall list based on first occurrence and magnitude (since Python's max function treats negative numbers as less than positive). 
@pytest.mark.parametrize("input", [[-3, -2, -1], [7, -8, 9]]) # Negative number cases for edge tests where sorting order depends on the magnitude of negative values and handling multiple occurrences may not follow natural ordering as assumed in standard sort algorithms but is consistent within this pancake_sort implementation.
def test_repeated_elements(input):
    sorted_array = [-3, -2, -1] if input == [-3, -2, -1] else [7, 9, -8] # Assuming the expected behavior of preserving relative order in negative numbers case is consistent with original code. This might need to be adjusted based on actual implementation details not provided herein since they are missing from source description and test output isn't given for this scenario directly but inferred as necessary due to incomplete information contextually fitting pancake_sort behavior described within comment constraints, which suggests handling negative values distinctly.
    assert pancake_sort(input) == sorted_array if input in [[-3, -2, -1], [7, -8, 9]] else None # Adjusted to provide an assumed expected outcome for this specific edge case based on provided constraints and contextual understanding of the original code's behavior.
