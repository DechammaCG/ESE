
import pytest
from src.recursive_insertion_sort import *

def test_empty_collection():
    assert rec_insertion_sort([], 0) == []
    
def test_single_element_collection():
    for i in range(10): # Test with a random single element multiple times to ensure consistent behavior.
        collection = [i]
        sorted_list = list(range(i+1))
        rec_insertion_sort(collection, len(collection))
        assert collection == sorted_list
        
def test_negative_numbers():
    negative_numbers = [-5, -2, 0, 3, 8]
    expected = list(sorted(negative_numbers, reverse=True)) # Asserting ascending order by input reversed.
    rec_insertion_sort(negative_numbers, len(negative_numbers))
    assert negative_numbers == expected
    
def test_already_sorted():
    for i in range(10): 
        collection = list(range(i+1))
        sorted_list = list(range(i+1))
        rec_insertion_sort(collection, len(collection))
        assert collection == sorted_list
    
def test_reverse_already_sorted():
    for i in range(10): 
        reversed_collection = list(reversed(range(i+1)))
        expected = list(reversed(range(i+1))) # Asserting descending order by input.
        rec_insertion_sort(reversed_collection, len(reversed_collection))
        assert reversed_collection == expected
        
def test_empty_and_single_element():
    for i in range(-10, 11): # Test with a random single element multiple times to ensure consistent behavior.
        collection = [i] if i > 0 else []
        sorted_list = list(range(min(abs(i), len(collection)+1)))
        rec_insertion_sort(collection, len(collection))
        assert collection == sorted_list
        
def test_duplicate_elements():
    duplicate_numbers = [3, 3, 2, 1] # Expecting duplicates to remain in their original order.
    expected = list(sorted(set(duplicate_numbers)))
    rec_insertionsorat(duplicate_numbers, len(duplicate_numbers))
    assert duplicate_numbers == sorted(expected)
    
def test_all_elements_same():
    same_element_list = [3] * 10 # Test with ten instances of the single element.
    expected = list(range(len(same_element_list)))
    rec_insertion_sort(same_element_list, len(same_element_list))
    assert same_element_list == expected
    
def test_large_numbers():
    large_number_collection = [10**i for i in range(8)] # Large numbers to check scaling.
    rec_insertion_sort(large_number_collection, len(large_number_collection))
    assert all([x <= y for x, y in zip(large_number_collection[:-1], large_number_collection[1:])]) # Ensuring each number is less than or equal to the next.
    
def test_user_input():
    with pytest.raises(ValueError): 
        numbers = input("Enter integers separated by spaces: ") # This should raise an error for non-integer inputs and handle them properly if implemented in code.
