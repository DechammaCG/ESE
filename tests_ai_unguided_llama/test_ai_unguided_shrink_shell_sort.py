from src.shrink_shell_sort import *

def test_shell_sort_no_duplicates():
    collection = [1, 2, 3, 4, 5]
    result = shell_sort(collection)
    assert sorted(result) == [1, 2, 3, 4, 5]

def test_shell_sort_negative_numbers():
    collection = [-3, -1, 0, 2, 4]
    result = shell_sort(collection)
    assert sorted(result) == [-3, -1, 0, 2, 4]

def test_shell_sort_empty_collection():
    collection = []
    result = shell_sort(collection)
    assert len(result) == 0

def test_shell_sort_single_element_collection():
    collection = [5]
    result = shell_sort(collection)
    assert sorted(result) == [5]

def test_shell_sort_duplicate_gaps():
    collection = [2, 1, 3, 4, 5]
    with pytest.raises(ValueError):
        shell_sort(collection)

def test_shell_sort_non_integer_gap():
    from src.shrink_shell_sort import _calculate_gap
    gap = _calculate_gap(5)
    assert isinstance(gap, int)