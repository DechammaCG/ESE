import pytest
from src.bitonic_sort import * 

def test_comp_and_swap():
    arr = [12, 42, -21, 1]
    comp_and_swap(arr, 1, 2, 1)
    assert arr == [-21, 12, 42, 1]

    comp_and_swap(arr, 1, 2, 0)
    assert arr == [12, 42, -21, 1]

    comp_and_swap(arr, 0, 3, 1)
    assert arr == [1, 42, -21, 12]

    comp_and_swap(arr, 0, 3, 0)
    assert arr == [-21, 12, 42, 1]


def test_bitonic_merge():
    arr = [12, 42, -21, 1]
    bitonic_merge(arr, 0, 4, 1)
    assert arr == [-21, 1, 12, 42]

    bitonic_merge(arr, 0, 4, 0)
    assert arr == [42, 12, 1, -21]


def test_bitonic_sort():
    arr = [12, 34, 92, -23, 0, -121, -167, 145]
    bitonic_sort(arr, 0, 8, 1)
    assert arr == [-167, -121, -23, 0, 12, 34, 92, 145]

    bitonic_sort(arr, 0, 8, 0)
    assert arr == [145, 92, 34, 12, 0, -23, -121, -167]


def test_bitonic_sort_invalid_size():
    with pytest.raises(ValueError):
        bitonic_sort([1, 2, 3], 0, 4, 1)


def test_comp_and_swap_empty_array():
    arr = []
    with pytest.raises(IndexError):
        comp_and_swap(arr, 0, 1, 1)


def test_bitonic_merge_empty_array():
    arr = []
    with pytest.raises(IndexError):
        bitonic_merge(arr, 0, 4, 1)


def test_bitonic_sort_empty_array():
    arr = []
    bitonic_sort(arr, 0, 0, 1)
    assert arr == []


def test_comp_and_swap_with_floats():
    import numpy as np
    arr = [np.float64(12), np.float64(42), np.float64(-21), np.float64(1)]
    comp_and_swap(arr, 1, 2, 1)
    assert np.allclose(arr, [-21.0, 12.0, 42.0, 1.0])


def test_bitonic_merge_with_floats():
    import numpy as np
    arr = [np.float64(12), np.float64(42), np.float64(-21), np.float64(1)]
    bitonic_merge(arr, 0, 4, 1)
    assert np.allclose(arr, [-21.0, 1.0, 12.0, 42.0])


def test_bitonic_sort_with_floats():
    import numpy as np
    arr = [np.float64(12), np.float64(34), np.float64(92), np.float64(-23), np.float64(0), np.float64(-121), np.float64(-167), np.float64(145)]
    bitonic_sort(arr, 0, 8, 1)
    assert np.allclose(arr, [-167.0, -121.0, -23.0, 0.0, 12.0, 34.0, 92.0, 145.0])


def test_comp_and_swap_with_negative_numbers():
    arr = [np.int64(-12), np.int64(42), np.int64(-21), np.int64(1)]
    comp_and_swap(arr, 1, 2, 1)
    assert np.allclose(arr, [-21, -12, 42, 1])


def test_bitonic_merge_with_negative_numbers():
    import numpy as np
    arr = [np.int64(-12), np.int64(42), np.int64(-21), np.int64(1)]
    bitonic_merge(arr, 0, 4, 1)
    assert np.allclose(arr, [-21, -12, 42, 1])


def test_bitonic_sort_with_negative_numbers():
    import numpy as np
    arr = [np.int64(-12), np.int64(34), np.int64(92), np.int64(-23), np.int64(0), np.int64(-121), np.int64(-167), np.int64(145)]
    bitonic_sort(arr, 0, 8, 1)
    assert np.allclose(arr, [-167, -121, -23, 0, -12, 34, 92, 145])


def test_bitonic_sort_invalid_direction():
    with pytest.raises(ValueError):
        bitonic_sort([1, 2, 3], 0, 8, 0)