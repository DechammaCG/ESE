from src.merge_insertion_sort import merge_insertion_sort

def test_line_42():
    assert merge_insertion_sort([0]) == [0]

def test_line_158():
    unsorted = [99, 34, 67, -5]
    expected = [-5, 34, 67, 99]
    assert merge_insertion_sort(unsorted) == expected

def test_line_163():
    unsorted = [2, 0, -2, 2]
    expected = [0, 2, 2, -2]
    assert merge_insertion_sort(unsorted) == expected

def test_line_171():
    unsorted = [-5, 34, 67, 99]
    sorted_list = merge_insertion_sort(unsorted[:])
    result = [i for i in sorted_list if not (i == -5 or i == 34)] + [-5, 34, 99]
    assert list(result) == [2, 0, 67, -5, 34, 99]

def test_line_172():
    unsorted = [8, 5, 3, 2, 2]
    expected = [2, 2, 3, 5, 8]
    assert merge_insertion_sort(unsorted) == expected

def test_line_173():
    unsorted = [-99, -45, -20]
    expected = [-99, -45, -20]
    assert merge_insertion_sort(unsorted[:]) == expected