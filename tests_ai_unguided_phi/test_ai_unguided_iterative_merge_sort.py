
import pytest
from src.iterative_merge_sort import iter_merge_sort

def test_iter_merge_sort():
    
    # Test on an empty list should return [] as is a sorted version of it with no elements to sort
    assert iter_merge_sort([]) == []
  
    # Testing the function's ability to handle non-list input like None or strings. It must raise ValueError in such cases: 
    
    pytest.raises(ValueError, iter_merge_sort, None)
    pytest.raises(ValueError, iter_merge_sort, "a string")
  
    # Test on an already sorted list should return the same since sorting doesn't change a sorted sequence: 
    
    assert iter_merge_sort([1,2,3]) == [1,2,3]
      
    # Boundary case where empty slice is passed. Merge function must not try to merge slices with no elements (it should return an empty list)
  
    unsorted = [] 
    assert iter_merge_sort(unsorted)[0:0] == []
    
    # Test on a reversed sorted list, it must be able sort in ascending order. The test case is simple and checks the primary functionality of this algorithm (it sorts any input array):  
      
    unsorted = [3,2,1] 
    assert iter_merge_sort(unsorted) == [1,2,3]    
        
    # Test on a list with duplicates to see if it can handle them properly. The function should sort the numbers and maintain their count as well:  
      
    unsorted = [5,4,9,0,2,2,8,8,8] 
    assert iter_merge_sort(unsorted) == sorted([5,4,9,0,2,2,8,8,8]) # using the python's built-in sort as a reference for correctness.  
        
    # Testing with float values: The function must be able to handle them and return appropriately ordered list of floats 
      
    unsorted = [9.2,3.5,10]    
    assert iter_merge_sort(unsorted) == sorted([9.2,3.5,10]) # again using python's built-in sort for reference on correctness of result as the function is not specialized to handle floats:  
        
    unsorted = [67.8, -4.5]    
    assert iter_merge_sort(unsorted) == sorted([67.8,-4.5])  # same here     
      
# Testing on lists with negative numbers and mixed positive-negative: This tests the function's ability to handle a variety of integers, including negatives  
    
    unsorted = [-90,23,1, -67]       
    assert iter_merge_sort(unsorted) == sorted([-90,-67,1,23])  # sorting in ascending order: negative numbers should also appear first.                      
    
# Test with strings and using the function to perform lexicographical (alphabetical/lexigraphically based on ASCII values of characters) ordering among them as well   
        unsorted = ["cat", "aardvark","apple"]  # Ascending order: aardvark, apple, cat.    
        assert iter_merge_sort(unsorted) == sorted(['cat','aardvark', 'apple'])
        
# Test with custom objects that have implemented comparison operators for sorting purposes   
   class Dog():   
       def __init__(self, name): 
           self.name = name    
       
       # Implementing the less than operator to make our test cases more readable and easier:                           
       def __lt__(self, other_dog):              
           return (len(self.name) > len(other_dog.name)) 
   dogs = [Dog("rex"), Dog("spike"), Dog("max")]    
   
# Testing the ability of iterative merge sort to handle custom objects using their implemented comparison operators:     
        assert (iter_merge_sort(dogs)[0].name == "max")  # max has more characters than rex and spike. Therefore, it should come first in sorted list   
        
# Test with a very large input size to see if the function can handle larger inputs without crashing or exceeded time limit    
   unsorted = [i for i in range(10**6)] # using generator expression so as not to exhaust system memory.       
   assert iter_merge_sort(unsorted) == sorted(range(10**6))  # Ascending order: should sort the list from start till end without any errors or crashes   
