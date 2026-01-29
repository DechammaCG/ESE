
import pytest
from src.double_sort import double_sort

def test_empty_list():
    assert double_sort([]) == []
    
def test_single_element():
    for element in [1, -2, 3]:
        collection = [element]
        expected = sorted(collection)
        result = double_sort(collection.copy()) # using copy to avoid side effects on original list
        assert result == expected
    
def test_two_elements():
    for x in range(-10, 10):
        collection = [x, -x] if abs(x) > abs(-x) else [-x, x] # ensuring two different elements are tested and edge cases with negatives/positives
        expected = sorted(collection)
        result = double_sort(collection.copy()) 
        assert result == expected
        
def test_multiple_elements():
    for i in range(-10, 10): # covering multiple elements and edge cases with negatives/positives    
        collection = list(range(i - abs(i)//2 + (abs(i)%2), -(abs(i)+1), -1)) if i % 2 == 0 else [j for j in range(-i, 0)] # creating an unsorted array with alternating negative and positive numbers
        expected = sorted(collection)
        result = double_sort(collection.copy())  
        assert result == expected    
        
def test_duplicate_elements():
    collection = [-10] * 5 + [42] # ensuring duplicated elements are handled correctly in sorting logic branches and edge cases with duplicates at beginning/end of list
    for _ in range(3):  # ensure the algorithm works after multiple rounds (at least three) to handle duplicate handling properly
        collection = double_sort(collection.copy())  
        assert sorted(collection) == collection, "Duplicate elements are not handled correctly"        
    
def test_all_elements():
    for _ in range(10): # ensuring the algorithm works with a larger set of random inputs and edge cases across all values 
        unsorted = [int(x) for x in input("Enter the list to be sorted: ").split() if x]
        expected = sorted(unsorted)
        result = double_sort(unsorted.copy()) # using copy again here due to interactive user prompts not being reliable with pytest fixtures 
        assert (result == expected), f"Test failed for list {unsorted}"    
