from src.counting_sort import *

def test_counting_sort_empty():
    assert counting_sort([]) == []

def test_counting_sort_single_element():
    assert counting_sort([1]) == [1]

def test_counting_sort_multiple_elements():
    assert counting_sort([3, 2, 5, 1]) == [1, 2, 3, 5]

def test_counting_sort_negative_numbers():
    assert counting_sort([-3, -2, 1]) == [-3, -2, 1]

def test_counting_sort_duplicate_elements():
    assert counting_sort([2, 2, 1, 2]) == [1, 2, 2, 2]

def test_string_sort_empty():
    assert counting_sort_string("") == ""

def test_string_sort_single_character():
    assert counting_sort_string("a") == "a"

def test_string_sort_multiple_characters():
    assert counting_sort_string("hello world") == "dehllloorw"

def test_user_input():
    user_input = input("Enter numbers separated by a comma:\n").strip()
    unsorted = [int(item) for item in user_input.split(",")]
    expected_output = sorted(unsorted)
    assert counting_sort(unsorted) == expected_output

if __name__ == "__main__":
    test_counting_sort_empty()
    test_counting_sort_single_element()
    test_counting_sort_multiple_elements()
    test_counting_sort_negative_numbers()
    test_counting_sort_duplicate_elements()
    test_string_sort_empty()
    test_string_sort_single_character()
    test_string_sort_multiple_characters()
    test_user_input()