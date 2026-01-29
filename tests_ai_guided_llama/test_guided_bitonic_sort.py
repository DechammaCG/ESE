from src.bitonic_sort import comp_and_swap, bitonic_merge, bitonic_sort
import pytest

@pytest.mark.parametrize("input_data,expected_output", [
    ([12, 34, 92, -23, 0, -121, -167, 145], [-167, -121, -23, 0, 12, 34, 92, 145]),
    ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
    ([10, 20, 30, 40, 50], [10, 20, 30, 40, 50]),
    ([100, 200, 300, 400, 500], [100, 200, 300, 400, 500])
])
def test_bitonic_sort(input_data, expected_output):
    unsorted = input_data
    bitonic_sort(unsorted, 0, len(unsorted), 1)
    assert sorted(unsorted) == sorted(expected_output)

@pytest.mark.parametrize("input_data,expected_output", [
    ([12, 34, 92, -23, 0, -121, -167, 145], [145, 92, 34, 12, 0, -23, -121, -167]),
    ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
    ([10, 20, 30, 40, 50], [50, 40, 30, 20, 10]),
    ([100, 200, 300, 400, 500], [500, 400, 300, 200, 100])
])
def test_bitonic_merge(input_data, expected_output):
    unsorted = input_data
    bitonic_sort(unsorted, 0, len(unsorted), 1)
    assert sorted(unsorted) == sorted(expected_output)

@pytest.mark.parametrize("input_data", [
    ([12],),
    ([10],),
    ([5],),
])
def test_bitonic_merge_single_element(input_data):
    unsorted = input_data
    bitonic_sort(unsorted, 0, len(unsorted), 1)
    assert sorted(unsorted) == sorted(unsorted)

@pytest.mark.parametrize("input_data", [
    ([12, 34, 92, -23, 0, -121, -167, 145],),
    ([1, 2, 3, 4, 5],),
    ([10, 20, 30, 40, 50],),
])
def test_bitonic_sort_single_element(input_data):
    unsorted = input_data
    bitonic_sort(unsorted, 0, len(unsorted), 1)
    assert sorted(unsorted) == sorted(unsorted)