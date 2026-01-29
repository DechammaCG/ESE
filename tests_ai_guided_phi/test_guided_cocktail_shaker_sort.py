import pytest
from src.cocktail_shaker_sort import cocktail_shaker_sort

def test_cocktail_sort_mixed():
    assert cocktail_shaker_sort([-4, 5, 0, 1, 2, 11]) == [-4, 0, 1, 2, 5, 11]

def test_cocktail_sort_floats():
    assert cocktail_shaker_sort([0.1, -2.4, 4.4, 2.2]) == [-2.4, 0.1, 2.2, 4.4]

def test_cocktail_sort_strings():
    arr = ["elderberry", "banana", "date", "apple", "cherry"]
    assert cocktail_shaker_sort(arr) == ['apple', 'banana', 'cherry', 'date', 'elderberry']

def test_cocktail_sort_type_error():
    with pytest.raises(TypeError):
        cocktail_shaker_sort((-4, -5, -24, -7, -11))