from src.msd_radix_sort import *

def test_msd_radix_sort():
    assert msd_radix_sort([40, 12, 1, 100, 4]) == [1, 4, 12, 40, 100]
    assert msd_radix_sort([]) == []
    assert msd_radix_sort([123, 345, 123, 80]) == [80, 123, 123, 345]
    assert msd_radix_sort([1209, 834598, 1, 540402, 45]) == [1, 45, 1209, 540402, 834598]

def test_msd_radix_sort_inplace():
    lst = [1, 345, 23, 89, 0, 3]
    msd_radix_sort_inplace(lst)
    assert lst == sorted(lst)

    lst = [1, 43, 0, 0, 0, 24, 3, 3]
    msd_radix_sort_inplace(lst)
    assert lst == sorted(lst)

    lst = []
    msd_radix_sort_inplace(lst)
    assert lst == []

    try:
        lst = [-1, 34, 23, 4, -42]
        msd_radix_sort_inplace(lst)
        raise AssertionError
    except ValueError as e:
        assert str(e) == "All numbers must be positive"

test_msd_radix_sort()
test_msd_radix_sort_inplace()