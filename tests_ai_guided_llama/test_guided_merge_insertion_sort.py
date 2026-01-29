from src.merge_insertion_sort import *

def test_merge_insertion_sort_on_sorted_data():
    unsorted = [1, 2, 3, 4, 5]
    assert merge_insertion_sort(unsorted) == [1, 2, 3, 4, 5]

def test_merge_insertion_sort_on_unsorted_data_with_middle_element_in_between_first_and_last_elements():
    unsorted = [9, 10, 7, 8, 5]
    assert merge_insertion_sort(unsorted) == [5, 7, 8, 9, 10]

def test_merge_insertion_sort_on_unsorted_data_with_middle_element_at_end():
    unsorted = [4, 3, 2, 1, 0]
    assert merge_insertion_sort(unsorted) == [0, 1, 2, 3, 4]

def test_merge_insertion_sort_on_unsorted_data_with_last_element_in_the_middle():
    unsorted = [-5, -2, -45, 3, 7]
    assert merge_insertion_sort(unsorted) == [-45, -5, -2, 3, 7]

def test_merge_insertion_sort_on_unsorted_data_with_last_element_at_beginning():
    unsorted = [0, 99, -2, -5, -45]
    assert merge_insertion_sort(unsorted) == [0, -2, -5, -45, 99]

def test_merge_insertion_sort_on_unsorted_data_with_last_even_number_in_the_middle():
    unsorted = [-2, 3, 7, 8, 10]
    assert merge_insertion_sort(unsorted) == [-2, 3, 7, 8, 10]

def test_merge_insertion_sort_on_unsorted_data_with_last_odd_number_at_beginning():
    unsorted = [1, -5, -45, 0, 99]
    assert merge_insertion_sort(unsorted) == [0, 1, -5, -45, 99]