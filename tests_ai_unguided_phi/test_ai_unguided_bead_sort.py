
from src.bead_sort import *
import pytest

def test_bead_sort():
    assert bead_sort([]) == []
    
    # Test with positive integers of various lengths and distributions
    input_list = [1, 3, 2, 5, 4]
    expected_output = sorted(input_list)
    assert bead_sort(input_list) == expected_output

    # Test boundary condition: empty list after sorting operation (no change in place sort logic applied here for simplicity of testing).
    
    # Test with negative integers to ensure proper TypeError is raised.
    input_with_negative = [1, 3, -2, 5, 4]
    with pytest.raises(TypeError):
        bead_sort(input_with_negative)

def test_bead_sort_exception():
    # Test that a TypeError is raised when negative integers are in the input sequence.
    
    def test_type_error():
        with pytest.raises(TypeError):
            bead_sort([5, 4, "string", -1])
        
    test_type_error()
    
def test_bead_sort_non_integer():
    # Test that a TypeError is raised when non-integers are in the input sequence.
    
    def test_int_conversion_error():
        with pytest.raises(TypeError):
            bead_sort([5, 4, float("3"), [1]])
        
    test_int_conversion_error()
