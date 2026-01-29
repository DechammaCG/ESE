
import pytest
from src.shell_sort import shell_sort

@pytest.fixture
def empty_list():
    return []

@pytest.fixture
def single_element_list():
    return [1]

@pytest.fixture
def multiple_elements_list(empty_list):
    empty_list.extend([3, 2, 5, 4])
    return empty_list

def test_shell_sort_on_empty_list():
    assert shell_sort(empty_list) == []
    
def test_shell_sort_single_element_list():
    assert shell_sort(single_element_list) == [1]
    
def test_shell_sort_multiple_elements_ascending():
    unsorted = multiple_elements_list()
    sorted_unsorted = shell_sort(unsorted)
    for i in range(len(sorted_unsorted) - 1):
        assert sorted_unsorted[i] <= sorted_unsorted[i + 1]
    
def test_shell_sort_multiple_elements_descending():
    unsorted = multiple_elements_list()
    # Reverse the list to make it descending before sorting.
    reversed_input = [6, 5, 4, 3, 2, 1]
    sorted_unsorted = shell_sort(reversed_input)
    for i in range(len(sorted_unsorted) - 1):
        assert sorted_unsorted[i] >= sorted_unsorted[i + 1]
    
def test_shell_sort_mixed_elements():
    unsorted = multiple_elements_list()
    # Include a mix of numbers and non-integer values.
    mixed_input = [3, 'a', -5, None, 2]
    with pytest.raises(TypeError):
        shell_sort(mixed_input)
    
def test_shell_sort_negative_numbers():
    unsorted = [-10, -4, -2, -8]
    sorted_unsorted = shell_sort(unsorted)
    for i in range(len(sorted_unsorted) - 1):
        assert sorted_unsorted[i] <= sorted_unsorted[i + 1]
    
def test_shell_sort_duplicate_elements():
    unsorted = [3, 2, 5, 2, 4]
    expected_result = [2, 2, 3, 4, 5]
    sorted_unsorted = shell_sort(unsorted)
    assert sorted_unsorted == expected_result
    
def test_shell_sort_large_gap():
    large_list = list(range(100))[::-1]  # Large negative numbers in descending order.
    for gap in [701, 301, 132]:
        sorted_unsorted = shell_sort(large_list)
        assert all(x <= y for x, y in zip(sorted_unsorted, large_list))
        
def test_shell_sort_random_input():
    import random
    unsorted = [random.randint(-1000, 1000) for _ in range(50)]
    sorted_unsorted = shell_sort(unsorted)
    assert all(x <= y for x, y in zip(sorted_unsorted, sorted(unsorted)))
    
def test_shell_sort_with_user_input():
    user_input = input("Enter numbers separated by a comma:\n").strip()
    unsorted = [int(item) for item in users['input'].split(",")]
    assert shell_sort(unsorted) == sorted(unsorted)
