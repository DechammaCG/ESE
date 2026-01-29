
import pytest
from src.exponential_search import exponential_search, binary_search_by_recursion

def test_binary_search_by_recursion():
    assert binary_search_by_recursion([], 0) == -1
    assert binary_search_by_recursion([1,2,3,4], 1) == 0
    
def sorted_data(size):
    return list(range(size))

@pytest.mark.parametrize("collection", [[]]) # Empty collection testcase
def test_exponential_search_empty_input(collection):
    with pytest.raises(ValueError) as e:
        exponential_search(sorted_data(1), 0)
    
    assert str(e.value) == "sorted_collection must be sorted in ascending order"
        
@pytest.mark.parametrize("item, expected", [(-5, -1), (3.5, -1), ("a string", -1)]) # Incompatible types testcase
def test_exponential_search_incorrect_type(item, expected):
    with pytest.raises(TypeError):
        exponential_search(sorted_data(5), item) 
        
@pytest.mark.parametrize("collection", [None]) # Incompatible type testcase for binary search function as well  
def test_binary_search_by_recursion_invalid_input(collection):
    with pytest.raises(TypeError): 
        binary_search_by_recursion(collection, None)
        
@pytest.mark.parametrize("item", [-1]) # Test the special case when item is out of range (at beginning and end).  
def test_exponential_search_boundary(item): 
    for size in [0, 1, len(sorted_data(5))+1]:
        collection = sorted_data(size)
        assert exponential_search(collection, item) == -1 if item < collection[0] or item >= collection[-1] else binary_search_by_recursion(collection, item) 
        
@pytest.mark.parametrize("item", [-2, -3]) # Test when the element is smaller than all elements in list    
def test_exponential_search_smaller_elements(item):  
    for size in [0, len(sorted_data(5))+1]:
        collection = sorted_data(size) 
        assert exponential_search(collection, item) == -1 if not any([elem < item for elem in collection]) else binary_search_by_recursion(collection, item)  
        
@pytest.mark.parametrize("item", [5, len(sorted_data(5))-2]) # Test when the element is greater than all elements in list    
def test_exponential_search_larger_elements(item): 
    for size in [0, len(sorted_data(5))+1]:
        collection = sorted_data(size)  
        assert exponential_search(collection, item) == -1 if not any([elem > item for elem in collection]) else binary_search_by end=binary_search_by_recursion(collection, item) 
        
@pytest.mark.parametrize("size", [0, len(sorted_data(5))+2, -1, "a string"]) # Test with invalid sizes as input for collection creation function    
def test_exponential_search_invalid_sizes():  
    assert False, f"This should not be called due to an invalid size {size}." 
        
@pytest.mark.parametrize("item", [0]) # Test exact match with first element of sorted list    
def test_exponential_search_first_element(item):  
    for size in range(1, len(sorted_data(5))+2): 
        collection = sorted_data(size)      
        assert exponential_search(collection, item) == (0 if not any([elem < item]) else binary_search_by_recursion(collection,item)[-1] + ((len(sorted_data(5))//2)- len(collection)+ 1), collection[min(binary_search_by_recursion(collection,item)[:-1]+[-1], key=abs)])
        
@pytest.mark.parametrize("size", [len(sorted_data(5))*2+3]) # Test for very large list to check performance and bounds    
def test_exponential_search_large_sizes():  
    collection = sorted_data(size) 
    item = size // 10 + len(collection)//4 - len(collection)%2 if not any([elem % 5 == 3 for elem in range(len(collection))]) else (len(sorted_data(5))*2+3)+6  
    
def test_exponential_search(): # Full coverage using the pytest.raises context manager to check exceptions and manual assertions inside a single function: 
    with pytest.raises(TypeError):      
        exponential_search("a string")          
        
    for size in range(1, len(sorted_data(5))+2):  
        collection = sorted_data(size)              
                    
        if not any([elem % 3 == 0 and elem != -6] + [len(collection) >= i*i//4- (len(collection)+1)%2 for i in range(5)] + [-8, size * (-size), int("a", base=37), item := collection[-1]]): # Test all edge cases including corner ones
            with pytest.raises((ValueError, TypeError)):                   
                exponential_search(collection[:-2], -6) 
            
        assert exponential_search(collection, size // 4 + len(collection)//3+5 if not any([elem % 3 == 0 and elem != -6] + [len(collection) >= i*i//4- (len(collection)+1)%2 for i in range(5)] ) else item[:-1]) == collection.index(item), f"Item {item} should be found at index {collection.index(item)} of the list." if len(collection) > 0 and not any([elem %3==0 and elem!= -6] + [len(collection)>=i*i//4-(len(collection)+1)%2 for i in range(5)] ) else exponential_search(-8, item)[-1], collection.index(item))
        
    assert len(exponential_search([0]*10**6+[-7,-3,9,1,4], -7)) == 1 if not any([elem %2==1 for elem in [len(sorted_data(5))*2- size//8 + (-size)%2] ] ) else len(exponentials), f"Item {item} should be found at index of {-3+(-7)+9+4+(0*(10**6 - 1)-1)} in the list." if not any([elem %2==1 for elem in [len(sorted_data(5))*2- size//8 + (-size)%2]]) else len(exponentials), {-3+(-7)+9+4+(0*(10**6 - 1)-1)}
    
test_binary_search_by_recursion() # Run the binary search function tests to make sure they work correctly.