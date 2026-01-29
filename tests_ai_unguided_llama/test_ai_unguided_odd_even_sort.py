from src.odd_even_sort import *

def test_odd_even_sort_empty_list():
    assert odd_even_sort([]) == []

def test_odd_even_sort_single_element_list():
    assert odd_even_sort([1]) == [1]

def test_odd_even_sort_already_sorted_list():
    assert odd_even_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_odd_even_sort_reverse_sorted_list():
    assert odd_even_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_odd_even_sort_duplicate_elements():
    assert odd_even_sort([4, 2, 9, 6, 23, 12, 34, 0, -14]) == [-14, 0, 2, 4, 6, 9, 12, 23, 34]

def test_odd_even_sort_negative_numbers():
    assert odd_even_sort([-10, -1, 10, 2]) == [-10, -1, 2, 10]

def test_odd_even_sort_positive_numbers():
    assert odd_even_sort([1, 2, 3, 4]) == [1, 2, 3, 4]

def test_odd_even_sort_mixed_types():
    with pytest.raises(TypeError):
        odd_even_sort([1, 'a', True])

def test_odd_even_sort_non_numeric_elements():
    with pytest.raises(ValueError):
        odd_even_sort([1, 'a', 3.14])