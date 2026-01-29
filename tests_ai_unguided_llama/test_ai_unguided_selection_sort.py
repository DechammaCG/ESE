from src.selection_sort import *

def test_selection_sort_empty_collection():
    assert selection_sort([]) == []

def test_selection_sort_single_element_collection():
    assert selection_sort([5]) == [5]

def test_selection_sort_already_sorted_collection():
    assert selection_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_selection_sort_reverse_sorted_collection():
    assert selection_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_selection_sort_duplicate_elements_collection():
    assert selection_sort([5, 2, 8, 6, 1, 9, 4, 7, 3]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]

def test_selection_sort_negative_numbers_collection():
    assert selection_sort([-1, -2, -3, -4, -5]) == [-5, -4, -3, -2, -1]

def test_selection_sort_zero_collection():
    assert selection_sort([0, 0, 0]) == [0, 0, 0]

def test_input_validation_empty_string():
    with pytest.raises(ValueError):
        selection_sort(input())

def test_input_validation_non_numeric_input():
    with pytest.raises(TypeError):
        selection_sort("123a")

if __name__ == "__main__":
    user_input = input("Enter numbers separated by a comma:\n").strip()
    unsorted = [int(item) for item in user_input.split(",")]
    sorted_list = selection_sort(unsorted)
    print("Sorted List:", sorted_list)