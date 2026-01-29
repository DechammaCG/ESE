
import pytest
from src.bitonic_sort import bitonic_merge, comp_and_swap, bitonic_sort

def test_comp_and_swap():
    array = [40, -15]
    index1, index2, direction = 0, 1, 1
    expected = [-15, 40]
    
    comp_and_swap(array.copy(), index1, index2, direction)
    assert array == expected, f"Expected {expected}, got {array}"

def test_bitonic_merge():
    array = [3, -15, 40]
    low, length = 0, len(array)
    
    bitonic_merge(array.copy(), low, length, direction=1)
    expected = [-15, 3, 40]
    
    assert array == expected, f"Expected {expected}, got {array}"

def test_bitonic_sort():
    user_input = "7,-2,9,8,6,10,-3"
    unsorted = [int(item.strip()) for item in user_input.split(",")]
    
    bitonic_sort(unsorted.copy(), 0, len(unsorted), direction=1)
    expected = [-10, -3, -2, 6, 7, 8, 9]
    
    assert unsorted == expected, f"Expected {expected}, got {unsorted}"

def test_bitonic_sort_empty():
    with pytest.raises(ValueError):
        bitonic_sort([], 0, len([]), direction=1)
        
@pytest.mark.parametrize("user_input", [None, [], "a"])
def test_bitonic_main(monkeypatch, user_input):
    def mocked_input(): return str(user_input) if user_input else ""
    
    monkeypatch.setattr('builtins.input', lambda _: mocked_input())
    
    unsorted = [int(item.strip()) for item in input().split(",")]
    
    bitonic_sort(unsorted, 0, len(unsorted), direction=1)
    expected = [-3, -2, 6, 7, 8, 9, 10] if user_input else []
    
    assert unsorted == expected, f"Expected {expected}, got {unsorted}"
