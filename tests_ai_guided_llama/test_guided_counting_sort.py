from src.counting_sort import *

def test_counting_sort_string():
    assert counting_sort_string("thisisthestring") == "eghhiiinrsssttt"

def test_specific_lines():
    unsorted = [12, 26, 27, 30, 31, 32, 35, 36, 39, 40, 44, 45, 48, 52, 53, 54, 56, 59, 64, 67, 69, 71, 72, 73]
    expected = [12, 26, 27, 30, 31, 32, 35, 36, 39, 40, 44, 45, 48, 52, 53, 54, 56, 59, 64, 67, 69, 71, 72, 73]
    assert counting_sort(unsorted) == expected

def test_empty_collection():
    assert counting_sort([]) == []

def test_min_zero_max_one():
    assert counting_sort([0, 1]) == [0, 1]

test_counting_sort_string()
test_specific_lines()
test_empty_collection()