import operator


from src.strand_sort import *


def test_strand_sort():
    # Test normal sorting
    result = strand_sort([4, 3, 5, 1, 2])
    assert result == [1, 2, 3, 4, 5], f"Expected [1, 2, 3, 4, 5] but got {result}"

    # Test reverse sorting
    result = strand_sort([4, 3, 5, 1, 2], reverse=True)
    assert result == [5, 4, 3, 2, 1], f"Expected [5, 4, 3, 2, 1] but got {result}"

    # Test empty list
    result = strand_sort([], reverse=False)
    assert result == [], f"Expected [] but got {result}"

    # Test single element list
    result = strand_sort([4], reverse=False)
    assert result == [4], f"Expected [4] but got {result}"

    # Test duplicate elements
    result = strand_sort([1, 2, 2, 3, 3, 3])
    assert result == [1, 2, 2, 3, 3, 3], f"Expected [1, 2, 2, 3, 3, 3] but got {result}"

    # Test reverse sorting with duplicate elements
    result = strand_sort([1, 2, 2, 3, 3, 3], reverse=True)
    assert result == [3, 3, 3, 2, 2, 1], f"Expected [3, 3, 3, 2, 2, 1] but got {result}"

    # Test None solution
    def test_none_solution(arr):
        return strand_sort(arr)

    result = test_none_solution([4, 3, 5, 1, 2])
    assert result == [1, 2, 3, 4, 5], f"Expected [1, 2, 3, 4, 5] but got {result}"

    # Test None solution with reverse
    def test_none_reverse_solution(arr):
        return strand_sort(arr, reverse=True)

    result = test_none_reverse_solution([4, 3, 5, 1, 2])
    assert result == [5, 4, 3, 2, 1], f"Expected [5, 4, 3, 2, 1] but got {result}"


def test_strand_sort_empty_list():
    with pytest.raises(RecursionError):
        strand_sort([], reverse=False)


def test_strand_sort_single_element():
    assert strand_sort([4]) == [4], f"Expected [4] but got {strand_sort([4])}"