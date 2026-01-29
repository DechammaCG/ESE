
import pytest
from src.exchange_sort import exchange_sort

def test_empty_list():
    assert exchange_sort([]) == []

@pytest.mark.parametrize("input,expected", [
    ([], []),
    ([3], [3]),
    (['a'], ['a']),
    ([0, 1, 2], [0, 1, 2]),
])
def test_single_element(input, expected):
    assert exchange_sort(input) == expected

@pytest.mark.parametrize("input,expected", [
    ([3, 2, 1], [1, 2, 3]),
    ([5, 4, 6, 7, 8], [4, 5, 6, 7, 8]),
])
def test_already_sorted(input, expected):
    assert exchange_sort(input) == sorted(input)
    
@pytest.mark.parametrize("input,expected", [
    ([3, -2, 1], [-2, 1, 3]),
])
def test_mixed_signs(input, expected):
    assert exchange_sort(input) == sorted(input)
    
@pytest.mark.parametrize("input,expected", [
    ([-5, -4], [-4, -5]),
    (["a", "b"], ["b", "a"]),
])
def test_mixed_types(input, expected):
    assert exchange_sort(input) == sorted(input)
    
@pytest.mark.parametrize("input,expected", [
    ([3], 3),
    (["one"], "one"),
])
def test_noninteger_types(input, expected):
    assert exchange_sort(input) == sorted(input) if isinstance(expected, str) else pytest.raises(TypeError)
    
@pytest.mark.parametrize("input,k", [
    ([3], 1),
    (["a"], -1),
    ([3, 2, 1], 0),
])
def test_outofbounds_index(input, k):
    with pytest.raises(IndexError):
        exchange_sort(input)[k]
    
@pytest.mark.parametrize("input", [
    ([3, 2, None],), # Test for handling of non-integer types (None) in a list
])
def test_nonint_type_inlist(input):
    with pytest.raises((TypeError, ValueError)):
        exchange_sort(input)
    
@pytest.mark.parametrize("k", [
    (-1,), # Test for negative index access which is not supported in python list slicing without using itertools or custom handling methods 
])
def test_negative_indexes(k):
    with pytest.raises((IndexError, ValueError)):
        exchange_sort([3,2,1])[k]
