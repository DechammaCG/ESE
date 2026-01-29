
import pytest
from src.abs import *

def test_abs_val():
    assert abs_val(0) == 0, "Test Case 1 Failed"
    assert abs_val(34) == 34, "Test Case 2 Failed"
    assert abs_val(-100000000000) == 100000000000, "Test Case 3 Failed with large negative value"
    
def test_abs_min():
    a = [-3, -1, 2, -11]
    assert abs_min(a) == -11, "Test Case for min failed"

def test_abs_max():
    a = [-3, -1, 2, -11]
    assert abs_max(a) == -11, "Test Case for max with negative values failed"
    
    b = [0, 5, -8, 7]
    assert abs_max(b) == 8, "Test case for mixed positive and negative numbers in list failed."

def test_abs_min():
    a = [-3, -1, 2, -11]
    with pytest.raises(ValueError):
        abs_min([])   # Test Case: empty sequence passed to function should raise Value Error.
    
    b = [0, 5, -8, 7]
    assert abs_min(b) == 0, "Test case for min with mixed positive and negative numbers in list failed."

def test_abs_max_sort():
    a = [-34, 12, -9, 22]
    result = abs_max_sort(a)
    assert result == 22, "Test case for max sort with mixed positive and negative numbers failed."    
        
if __name__ == "__main__":

    test_abs_val()
