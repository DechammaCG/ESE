
import pytest
from src.msd_radix_sort import msd_radix_sort, msd_radix_sort_inplace

@pytest.mark.parametrize("input_list", [
    ([], None),           # Empty list test case
    ([123], None),        # Single-element nonnegative integer list
    ([0, 55, -4, 2], ValueError),       # Nonnegative and negative integers mixed
    ([1, 2, 3], msd_radix_sort([1, 2, 3]) == [1, 2, 3]),     # Positive integer list sorted in ascending order
    (list(range(10)), expected=sorted(list(range(10)))),              # Range of integers from 0 to 9 included
    ([456], msd_radix_sort([456]) == [456]),                        # Single-element list containing an integer
    (None, pytest.raises(TypeError)),                            # None input test case for function with parameter validation
    ({1: 'a', 2: 'b'}, pytest.raises(ValueError))             # Mixed data types in the list which should raise ValueError on execution of msd_radix_sort
])
def test_msd_radix_sort(input_list):
    if isinstance(expected, type) and expected == TypeError:
        with pytest.raises(TypeError):
            # Test function without parameters should raise a TypeError for non-list input types like dictionaries or None values
            msd_radix_sort(*input_list)  
    else:
        if isinstance(expected, type) and expected == ValueError:
            with pytest.raises(ValueError):
                # Test function without parameters should raise a ValueError for non-integer or negative input values where msd_radix_sort_inplace raises an error on execution of _msd_radix_sort_inplace due to the `if not list_of_ints` condition and if any value in that list is less than zero
                with pytest.raises(ValueError):
                    msd_radix_sort_inplace(*input_list)  
        else:    
            input, expected = input_list[:2]
            
            # Test the output of radix sort against sorted integers using built-in sorting function for comparison
            result = msd_radix_sort(input) if not isinstance(expected, type) and not callable(expected) else expected
            assert result == pytest.raises(TypeError) or (result == actual_output), f"Input: {input} Expected TypeError for non-list input values like dictionaries."
