
import pytest
from src.slowsort import *

def test_slowsort():
    # Test with an already sorted list to check if it remains the same after calling 'slowsort'
    
    sequence = [1,2,3,4,5]
    original_sequence = sequence.copy()
    slowsort(sequence)
    assert sequence == original_sequence  # Boundary condition: input is already sorted list and ensuring no-change in the output  
                                           
    
def test_slowsort_reverse():
    # Test with a reverse ordered list to check if it sorts correctly, but slowly.       
    
    sequence = [5,4,3,2,1] 
    slowsort(sequence)
    assert sequence == sorted(sequence), "Expected sorting"  
                     

     
def test_slowsort_empty():  
    # Test with an empty list to check for proper handling, and no side effect due to incorrect logic branching when start or end are not given.        
        
    sequence = []      
    slowsort(sequence)    
    assert len(sequence) == 0                            
     
def test_slowsort_singleton():  
    # Test with a single-element list to check if it behaves as expected and no action is needed.       
        
    sequence = [42]          
    original_sequence=[]         
    
    slowsort(sequence) 
            
    assert len(sequence) == len(original_sequence), "Single element lists should remain the same after sorting"  
                     
def test_slowsort_unsorted():  
    # Test with an unsorted list to check if it sorts correctly. This checks all logic branches of code, including where end is always smaller than start in recursive calls 
    
    sequence = [34,15,-9,26]      
    original_sequence=list(sequence)  
                     
    slowsort(sequence)        
    
    assert sorted(original_sequence) == sequence,"Expected sorting"           # Unsorted input list should get correctly sorted. The output will not be in order due to the nature of 'slowsort' 
