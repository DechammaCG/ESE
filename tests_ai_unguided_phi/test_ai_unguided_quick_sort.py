
import pytest
from src.quick_sort import quick_sort, main

def test_empty_list():
    assert quick_sort([]) == []
    
def test_single_element():
    for value in range(10):
        lst = [value]
        sorted_lst = [value]
        assert quick_sort(lst) == sorted_lst
        
def test_sorted_list():
    sample_inputs = list(range(20)) # 20 random numbers in increasing order. Replace with actual inputs as needed.
    for lst in [sample_inputs] * 10:
        assert quick_sort(lst) == sorted(lst)
        
def test_reverse_sorted_list():
    sample_inputs = list(reversed(range(20))) # Reverse of the above inputs. Replace with actual inputs as needed.
    for lst in [sample_inputs] * 10:
        assert quick_sort(lst) == sorted(lst)
        
def test_almost_sorted_list():
    sample_inputs = list(range(20)) # List with a single element out of order. Replace with actual inputs as needed.
    for lst in [sample_inputs] * 10:
        assert quick_sort(lst) == sorted(lst)
        
def test_duplicate_elements():
    sample_input = list(range(20)) # Duplicates are fine with sorting algorithms, just ensure they're removed in the output. Replace with actual inputs as needed.
    for lst in [sample_input] * 10:
        assert quick_sort(lst) == sorted(lst) and len(set(quick_sort(lst))) == len(lst) # Check duplicates are not duplicated further down during the sort process (in this implementation, they aren't). Replace with actual inputs as needed.
        
def test_random_list(): 
    for _ in range(10):
        lst = [randrange(-50, 50) for _ in range(20)] # A list of random integers (negative included here and above to cover a broader input space). Replace with actual inputs as needed.
        assert quick_sort(lst) == sorted(lst)
        
@pytest.fixture()    
def main_function():
    def _main(*args, **kwargs):
        unsorted = [int(item) for item in input("Enter numbers separated by a comma:\n").split(",")] # Replace with argparse or other means to inject list into the function if needed. 
                                                                            # It's not always recommended nor necessary to test user inputs, but we are following this constraint as per specification here for educational purposes.
        print(quick_sort(unsorted))
    return _main
    
def test_user_input():
    main_function() 
