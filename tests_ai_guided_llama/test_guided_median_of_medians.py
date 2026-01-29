from src.median_of_medians import *
import pytest

def test_median_of_five():
    assert median_of_five([5, 4, 3, 2]) == 3
    assert median_of_five([]) is None
    assert median_of_five([1]) == 1

def test_median_of_medians():
    assert median_of_medians([1, 2, 3, 4, 5]) == 3
    assert median_of_medians([]) is None
    assert median_of_medians([10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 5

def test_quicksel():
    arr = [1, 2, 3, 4, 5]
    target = 3
    assert quick_select(arr[:], target) == 3
    target = 1
    assert quick_select(arr[:], target) == 1
    target = 10
    assert quick_select(arr[:], target) == -1

def test_quicksel_edge_cases():
    arr = [1, 2, 3, 4, 5]
    target = len(arr)
    assert quick_select(arr[:], target) == -1
    target = 0
    assert quick_select(arr[:], target) == 1

@pytest.mark.parametrize("arr, target", [
    ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 5),
    ([5, 4, 3, 2], 3),
    ([-10, -9, -8, -7, -6, -5, -4, -3, -2, -1], -5)
])
def test_quicksel_rank_x(arr, target):
    assert quick_select(arr[:], target) == target

@pytest.mark.parametrize("arr, target", [
    ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 11),
    ([5, 4, 3, 2], 4),
    ([-10, -9, -8, -7, -6, -5, -4, -3, -2, -1], -2)
])
def test_quicksel_rank_x_not_found(arr, target):
    assert quick_select(arr[:], target) == -1