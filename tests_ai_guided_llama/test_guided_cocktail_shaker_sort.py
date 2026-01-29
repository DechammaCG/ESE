from src.cocktail_shaker_sort import *
import pytest

def test_8():
    assert cocktail_shaker_sort([4, 5, 2, 1, 2]) == [1, 2, 2, 4, 5]

def test_32():
    assert cocktail_shaker_sort([-4, 5, 0, 1, 2, 11]) == [-4, 0, 1, 2, 5, 11]

def test_34():
    assert cocktail_shaker_sort([0.1, -2.4, 4.4, 2.2]) == [-2.4, 0.1, 2.2, 4.4]

def test_35():
    assert cocktail_shaker_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_38():
    with pytest.raises(TypeError):
        cocktail_shaker_sort(("a", "b", "c"))

def test_39():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([{"x": 1}, {"y": 2}])

def test_40():
    assert cocktail_shaker_sort([-4, -5, -24, -7, -11]) == [-24, -11, -7, -5, -4]

def test_41():
    assert cocktail_shaker_sort(["elderberry", "banana", "date", "apple", "cherry"]) == ['apple', 'banana', 'cherry', 'date', 'elderberry']

def test_43():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([-4, -5, 0.1, -7, -11])

def test_44():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([{"x": 1}, {"y": 2}])

def test_46():
    assert cocktail_shaker_sort([[1], [3, 4], [6]]) == [[1], [3, 4], [6]]

def test_49():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([{"x": 1}, {"y": 2}])

def test_50():
    assert cocktail_shaker_sort([[0.1, -2.4], [4.4, 2.2]]) == [-2.4, 0.1, 2.2, 4.4]

def test_51():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([{"x": 1}, {"y": 2}])

def test_52():
    assert cocktail_shaker_sort([[3], [5, 6]]) == [[3], [5, 6]]

def test_54():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([{"x": 1}, {"y": 2}])

def test_55():
    assert cocktail_shaker_sort([[0.1, -2.4, 4.4, 2.2]]) == [-2.4, 0.1, 2.2, 4.4]

def test_57():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([{"x": 1}, {"y": 2}])

def test_59():
    assert cocktail_shaker_sort([[3], [5, 6]]) == [[3], [5, 6]]

def test_62():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([{"x": 1}, {"y": 2}])

def test_63():
    assert cocktail_shaker_sort([[0.1, -2.4, 4.4, 2.2]]) == [-2.4, 0.1, 2.2, 4.4]

def test_65():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([{"x": 1}, {"y": 2}])

def test_66():
    assert cocktail_shaker_sort([[3], [5, 6]]) == [[3], [5, 6]]

def test_67():
    with pytest.raises(TypeError):
        cocktail_shaker_sort([{"x": 1}, {"y": 2}])

def test_68():
    assert cocktail_shaker_sort([[0.1, -2.4, 4.4, 2.2]]) == [-2.4, 0.1, 2.2, 4.4]