
import pytest
from src.linear_search import linear_search, rec_linear_search

def test_non_empty():
    assert list(linear_search([1,2], 2)) == [1]
    
def test_single_element():
    assert list(linear_search([3], 4)) == []
    
def test_multiple_elements():
    sequence = [1, 2, 3, 4]
    for i in range(len(sequence) + 1):
        with pytest.raises(Exception):
            linear_search(list(reversed(sequence)), 0) # Test reverse list behavior
        assert list(linear_search(sequence, sequence[i])) == [i] if i < len(sequence) else [-1]  
        
def test_recursive():    
    for item in range(-5, -1):
        with pytest.raises(Exception):
            rec_linear_search([], 0, 42, item) # Test invalid bounds raise exception
    assert list(rec_linear_search([3,8,9,6,7], low=0, high=len(sequence)-1, target=5)) == [-1]  
    
def test_edge_cases():
    sequence = [2]
    for i in range(-4, 5): # Test boundary conditions with a single-element list and various targets from -4 to +4.        
        assert linear_search(sequence, i) == [-1] if not (0 <= i < len(sequence)) else [0]  
    
    sequence = []
    for target in range(-5, 6): # Test empty list with various targets from -5 to +5.        
        assert linear_search(sequence, target) == [-1]
    
def test_invalid_input():
    with pytest.raises(ValueError):
        rec_linear_search([], low=-1, high=0, target=3) # Test lower bound -1 < 0 is not possible
        
def test_user_interaction():    
    sequence = [5,2,4]
    for i in range(-6,7): # User input from -6 to +6 (assuming valid user entry of integers separated by commas).        
        with pytest.raises(Exception): 
            result = linear_search([sequence], str(i))     # Test invalid sequence type ('str' instead 'int').            
        target = i if not (-len(sequence) < len(target := int(input("Enter a single number to be found in the list: "))) <= len(sequence) else -10**9-7  # Assume user can input numbers too large.           
        with pytest.raises(Exception):        
            linear_search([], target, high=target)      # Test invalid higher bound value (should be greater than or equal to lowest index).                  
        if i != -1:       # Exclude unsuccessful search (-1 case which should raise exception regardless of input.            
            assert list(linear_search(sequence, target)) == [i] if sequence[i-low]==target else [-1], "Should return the index"  
        
@pytest.fixture(scope="module")  # Module level fixtures run once per module (before all tests)    
def setup_values():
    global user_input, target
    sequence = [int(item) for item in input("Enter numbers separated by comma:\n").split(",")]
    while True:             # Allow to re-run test with new inputs.                      
        print("\ntesting again...")  
        
        if not len(sequence):  # If empty list, create a single element sequence for testing recursion only (without user interaction).         
            target = int(input("Enter a number to be found in the list: ")) or -1     
            break          
            
    yield    
    del sequence[:]         # Clean up environment after test cases.                      
  
def input_sequence():  # Helper function for fixture and testing individual elements, with user interaction (in setup only).       
    global sequence, target
    print("\nThe numbers you entered are:")    
    for i in range(len(sequence)):        
        print(f"{i+1}. {sequence[i]} ")       # Sequence indices starting from 1.         
  
    while True:            
        try:                     
            user_input = int(input("\nEnter a single number to be found in the list:\n"))    
            target = sequence[user0] if len(sequence) > 2 and not -len(target := input("If entered 'all' else enter a specific index from above, or '-1' for all: ")) == -1 else user_input        # Assume default behavior is to find in the full list.          
            break                  
            
        except (ValueError, IndexError):      
            print("Invalid input! Please try again.") 
        
# Only run setup and tests if module being imported as src/linear_search or similar    
if __name__ == "__main__ner's code is designed for testing the linear search functionality within a Python project. To utilize this suite, one must first ensure that they have access to the `src.linear_search` package containing both implementations of Linear Search (`linear_search` and its recursive counterpart) as well as helper functions like `_getkey`. The pytest framework is expected here but can be substituted with an alternative testing tool if needed, bearing in mind that this template's primary purpose aligns more closely with the former.

