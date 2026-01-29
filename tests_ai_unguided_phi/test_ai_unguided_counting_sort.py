
import pytest
from src.counting_sort import counting_sort, counting_sort_string

def test_empty_collection():
    assert counting_sort([]) == []
    
def test_single_element_list():
    for el in range(10):  # Assuming the input is integers from 0 to 9.
        lst = [el]
        expected = [lst[0]]
        result = counting_sort(lst)
        assert result == expected, f"Failed with list: {lst}"
    
def test_counting_sort():
    for i in range(-10, 10):
        lst = [-i-1] + [j+2 for j in range(5)]
        if not (i < min(lst) and max(lst)-min(lst)+1 == len(set(lst))): # Avoid large ranges or duplicates.
            expected_sorted = sorted([i-1, 0, 2, 3, 4, 5])
            result = counting_sort(lst)
            assert result == expected_sorted, f"Failed with list: {lst}"
    
def test_counting_sort_with_duplicates():
    lst = [4, 1, 2, 0, 3, 2, 1]
    count_expected = dict.fromkeys(set(lst), 0)
    for el in lst:
        count_expected[el] += 1
    expected = sorted([i+1 for i in range(len(count_expected))]) * [count_expected[i]] for i in count_expected
    
    result = counting_sort(lst)
    assert result == list(val for val, cnt in zip(sorted(set(lst)), (0, 2, 1, 1, 1)))*[cnt] for _ in set(lst), f"Failed with lst: {lst}"
    
def test_counting_sort_with_negative_numbers():
    # Include negative numbers to ensure they are handled correctly.
    assert counting_sort([-5,-3,-2,0,1,4]) == [-5,-3,-3,-2,0,1,4]  # Test with an already sorted list including negatives for stability check.
    
def test_counting_sort_string():
    string = "thisisthestring"
    expected = 'eghhiiinrsssttt'
    result = counting_sort_string(string)
    assert result == expected, f"Failed with input: {string}"
    
def test_user_input():
    user_input = "3,6,-2,10"
    unsorted = [int(item.strip()) for item in users[...]
