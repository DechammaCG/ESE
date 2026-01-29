import pytest
from src.msd_radix_sort import msd_radix_sort, msd_radix_sort_inplace

def test_msd_radix_sort_standard():
    # >>> msd_radix_sort([40, 12, 1, 100, 4])
    assert msd_radix_sort([40, 12, 1, 100, 4]) == [1, 4, 12, 40, 100]

def test_msd_radix_sort_empty():
    # >>> msd_radix_sort([])
    assert msd_radix_sort([]) == []

def test_msd_radix_sort_duplicates():
    # >>> msd_radix_sort([123, 345, 123, 80])
    assert msd_radix_sort([123, 345, 123, 80]) == [80, 123, 123, 345]

def test_msd_radix_sort_large():
    # >>> msd_radix_sort([1209, 834598, 1, 540402, 45])
    assert msd_radix_sort([1209, 834598, 1, 540402, 45]) == [1, 45, 1209, 540402, 834598]

def test_msd_radix_sort_value_error():
    # >>> msd_radix_sort([-1, 34, 45]) -> ValueError
    with pytest.raises(ValueError, match="All numbers must be positive"):
        msd_radix_sort([-1, 34, 45])

def test_msd_radix_inplace():
    # >>> lst = [1, 345, 23, 89, 0, 3]
    lst = [1, 345, 23, 89, 0, 3]
    msd_radix_sort_inplace(lst)
    assert lst == sorted([1, 345, 23, 89, 0, 3])