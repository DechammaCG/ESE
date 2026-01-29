
import pytest
from src.intro_sort import *  # Assuming the provided code is correctly indented and formatted into a module named 'src' with an intro_sort function in it.

def test_insertion_sort():
    assert insertion_sort([3,2,1]) == [1,2,3], "Failed on simple ascending order"
    # Add more tests for corner cases and other scenarios here... (omitted due to space constraints)
    
test_insertion_sort()
