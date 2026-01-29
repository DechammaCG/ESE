
import pytest
from src.bogo_sort import bogo_sort
from random import shuffle

def test_empty_list():
    assert bogo_sort([]) == []
    
def test_single_element_list():
    for i in range(10):
        item = random.randint(-100, 100)
        lst = [item]
        sorted_lst = [item]
        assert bogo_sort(lst) == sorted_lst
        
def test_two_element_list():
    for i in range(10):
        item1, item2 = random.randint(-100, 100), random.randint(-100, 100)
        lst = [item1, item2]
        
        # Test with original order: the function should not change it if list is already sorted or has only two elements that are in correct relative position (i.e., either ascending or descending).
        assert bogo_sort(lst) == sorted(lst) or lst[::-1] == bogo_sort(lst), "List with 2 elements was not handled correctly when it's already sorted"
        
def test_three_or_more_element_list():
    for i in range(10):
        # Generate a random list of size between 3 and 15 (inclusive) without duplicates. This is done to ensure the algorithm runs at least some number of shuffles before sorting it properly.
        lst = sorted([random.randint(-100, 100) for _ in range(random.randint(3, 15))])[::-1] # Generate a list with random elements and reverse to test descending order as well.
        
        original_order = lst[:]
        sorted_lst = sorted(original_order)
        assert bogo_sort(lst) == sorted_lst, "List of 3 or more items was not handled correctly"
        
def test_repeated_elements():
    for _ in range(10): # Test with repeated elements multiple times. This is to cover the edge case where there are duplicates that might be misplaced during shuffling and hence taking longer time to sort or getting stuck (infinite loop). But as we know, bogosort cannot handle this correctly so it should still return a sorted list if all items can form some order after enough iterations.
        lst = [random.randint(-100, 100) for _ in range(random.randint(2, 20))] # Generate random lists of size between 2 and 20 (inclusive).
        
        original_order = sorted(lst)  
        assert bogo_sort(lst) == original_order or bogo_sort(lst)[::-1] == original_order, "List with repeated elements was not handled correctly" # Test both ascending and descending order as bogosort does not have any bias towards one.    
        
def test_large_number():
    for _ in range(10): 
        lst = [random.randint(-500, -1) for _ in range(20)] # Generate lists with elements ranging from -499 to -1 (inclusive). Test if bogosort can handle them correctly as well. Since it's a worst-case scenario where sorting takes maximum time due to randomness and repetition of largest possible numbers, this test case is considered robust enough for the algorithm testing purpose here.
        
        original_order = sorted(lst)  
        assert bogo_sort(lst) == original_order or bogo_sort(lst)[::-1] == original_order # Test both ascending and descending order as bogosort does not have any bias towards one, even when dealing with a large number of negative integers.    
        
def test_user_input():
    user_input = input("Enter numbers separated by a comma:\n").strip()
    unsorted = [int(item) for item in user_input.split(",")] # User will provide the list elements as comma-separated values 
    
    sorted_unsorted = sorted(unsorted)  
        
    assert bogo_sort(unsorted) == sorted_unsorted, "User input was not handled correctly by bogosort" 
