from src.cocktail_shaker_sort import *

def test_cocktail_shaker_sort_empty_list():
    assert cocktail_shaker_sort([]) == []

def test_cocktail_shaker_sort_single_element_list():
    assert cocktail_shaker_sort([5]) == [5]

def test_cocktail_shaker_sort_already_sorted_list():
    assert cocktail_shaker_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_cocktail_shaker_sort_reverse_sorted_list():
    assert cocktail_shaker_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_cocktail_shaker_sort_unsorted_list():
    assert cocktail_shaker_sort([4, 5, 2, 1, 2]) == [1, 2, 2, 4, 5]

def test_cocktail_shaker_sort_negative_numbers():
    assert cocktail_shaker_sort([-4, -5, -24, -7, -11]) == [-24, -11, -7, -5, -4]

def test_cocktail_shaker_sort_mixed_data_types():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([1, 2, "3", 4.5])

def test_cocktail_shaker_sort_tuple_input():
    with pytest.raises(TypeError):
        cocktail_shaker_sort((-4, -5, -24, -7, -11))