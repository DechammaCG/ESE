import pytest
from src.binary_search import (
    bisect_left,
    bisect_right,
    insort_left,
    insort_right,
    binary_search,
    binary_search_std_lib,
    binary_search_with_duplicates,
    binary_search_by_recursion,
)
from typing import List

@pytest.fixture
def sorted_collection():
    return [0, 5, 7, 10, 15]

@pytest.mark.parametrize("function", (binary_search, binary_search_std_lib))
def test_standard_binary_search(function):
    assert function(sorted_collection(), 10) == 3

@pytest.mark.parametrize("function", (bisect_left, bisect_right))
def test_custom_bisection_functions(function):
    # Test with normal values and edge cases like empty list or single-element list
    assert function([], 10) == -1
    assert function([5], 5) == 0
    for value in [2, 3, 4]:
        mid = len(sorted_collection()) // 2
        if sorted_collection()[mid] < value:
            left_index = bisect.bisect_left(sorted_collection(), item=value) - 1
            assert function(sorted_collection(), value, lo=max(0, mid-1), hi=min(len(sorted_collection())-1, mid)) == (mid + 1 if sorted_collection()[mid] < value else left_index)
        elif sorted_collection()[mid] > value:
            right_index = bisect.bisect_right(sorted_collection(), item=value) - 0
            assert function(sorted_collection(), value, lo=max(0, mid+1), hi=min(len(sorted_collection())-1, mid)) == (mid + 1 if sorted_collection()[mid] > value else right_index)
    # Test with a list containing duplicates of the target element
    assert function([5, 7, 9], 5) == len(set(bisect.bisect_left(sorted_collection(), item=5))) - 1

@pytest.mark.parametrize("function", (insort_left, insort_right))
def test_custom_insertion_functions(function):
    for value in [2, 3, 4]:
        original = list(sorted_collection()) # Create a copy to ensure tests do not interfere with each other.
        function(original(), value)         # Insert the item into its correct position within sorted order without duplicates affecting result positions when using insort_right (which is less efficient).
    assert [0, 5] in [[*function([], x), *sorted_collection() for x in range(10)]] == [(bisect.bisect_left(sorted_collection(), item=x) - len(set(bisect.bisect_left(sorted_collection(), item=x))) if bisect.bisect_left(sorted_collection(), item=5) < len(sorted_collection()) else 0, x)]
    
@pytest.mark.parametrize("function", (binary_search, binary_search_by_recursion))
def test_binary_searches(function):
    assert function(sorted_collection(), 15) == len(sorted_collection()) - 1
    
@pytest.mark.parametrize("search", (binary_search, binary_search_std_lib))
def test_standard_library_binary_search(search):
    assert search([], 0) is None and not any()

# Add more tests to cover other aspects as needed...

if __name__ == "__main__":
    pytest.main()