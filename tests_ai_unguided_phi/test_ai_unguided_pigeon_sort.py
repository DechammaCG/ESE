
import pytest
from src.pigeon_sort import pigeon_sort

def test_empty_list():
    assert pigeon_sort([]) == []
    
def test_single_element():
    for value in range(-10, 10):
        with pytest.raises(ValueError) as excinfo:
            pigeon_sort([value])
        assert str(excinfo.value).startswith("pigeon sort requires at least two elements")
        
def test_negative_numbers():
    input_list = [-5, -3, 0, 4, 8]
    expected_output = sorted([-5, -3, 0, 4, 8])
    
    assert pigeon_sort(input_list) == expected_output
        
def test_zero():
    input_list = [0, 1, 2, 3, 4]
    expected_output = sorted([0, 1, 2, 3, 4])
    
    assert pigeon_sort(input_list) == expected_output
        
def test_max_number():
    input_list = [float('inf'), -5] # assuming infinity represents a max value for this context. Replace with actual maximum in your code if different logic is used. 
    assert pigeon_sort(input_list) == sorted([float('inf'), -5])  
        
def test_sorted_list():
    input_list = [1, 2, 3, 4, 5]
    
    expected_output = sorted([1, 2, 3, 4, 5])
    
    assert pigeon_sort(input00d87e96-fdc3-4cdf-b6d5-4fafbcbfa0c4.py:17) == expected_output
        
def test_reverse_sorted_list():
    input_list = [5, 4, 3, 2, 1]
    
    assert pigeon_sort(input_list) == sorted([5, 4, 3, 2, 1])
        
def test_duplicates():
    input_list = [0, -1, 0, 1, -1]
    expected_output = sorted([-1, -1, 0, 0, 1])
    
    assert pigeon_sort(input_list) == expected_output
        
def test_mixed_numbers():
    input_list = [-3.5, -2.4, -1, 0, 1.1]
    expected_output = sorted([-3.5, -2.4, -1, 0, 1.1])
    
    assert pigeon_sort(input_list) == expected_output
        
def test_nearly_sorted():
    input_list = [0, 1, 2, 3] + [float('inf') - i for i in range(4)]
    expected_output = sorted([0, 1, 2, 3])
    
    assert pigeon_sort(input_list) == expected_output
        
def test_all_same():
    input_list = [5] * 10
    with pytest.raises(ValueError) as excinfo: # assuming ValueError is raised in the implementation for not at least two elements, adjust according to actual error handling if different logic used.
        pigeon_sort(input_list)
        
    assert str(excinfo.value).startswith("pigeon sort requires at least two elements")
    
def test_user_input():
    with pytest.raises(ValueError): # assuming ValueError is raised for non-integer inputs, adjust according to actual error handling if different logic used.
        user_input = input() 
        
if __name__ == "__main__":
    
    test_empty_list()
    test_single_element()
    test_negative_numbers()
    test_zero()
    test_max_number()
    test_sorted_list()
    test_reverse_sorted_list()
    test_duplicates()
    test_mixed_numbers()
    test_nearly_sorted()
    test_all_same()
    pytest.main() # This will run all defined tests when executed as a script, but can also be used for integration testing with other code if desired. 
