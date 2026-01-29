from src.heap_sort import *

def test_heapify():
    unsorted = [1, 4, 3, 5, 2]
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [4, 5, 3, 1, 2]

    unsorted = [1, 4, 3, 5, 2]
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [5, 4, 3, 1, 2]

def test_heap_sort():
    unsorted = [0, 5, 3, 2, 2]
    result = heap_sort(unsorted)
    assert result == [0, 2, 2, 3, 5]

    unsorted = []
    result = heap_sort(unsorted)
    assert result == []

    unsorted = [-2, -5, -45]
    result = heap_sort(unsorted)
    assert result == [-45, -5, -2]

    unsorted = [3, 7, 9, 28, 123, -5, 8, -30, -200, 0, 4]
    result = heap_sort(unsorted)
    assert result == [-200, -30, -5, 0, 3, 4, 7, 8, 9, 28, 123]

def test_heapify_edge_case():
    unsorted = [1, 2, 3]
    heapify(unsorted, 0, len(unsorted))
    assert unsorted == [3, 2, 1]

def test_heap_sort_empty_list():
    unsorted = []
    result = heap_sort(unsorted)
    assert result == []

def test_heapify_invalid_index():
    unsorted = [1, 4, 3, 5, 2]
    with pytest.raises(IndexError):
        heapify(unsorted, -1, len(unsorted))

def test_heapify_invalid_heap_size():
    unsorted = [1, 4, 3, 5, 2]
    with pytest.raises(ValueError):
        heapify(unsorted, 0, -1)

def test_heap_sort_negative_numbers():
    unsorted = [-2, -5, -45]
    result = heap_sort(unsorted)
    assert result == [-45, -5, -2]

def test_user_input():
    user_input = "1, 4, 3, 5, 2"
    unsorted = [int(item) for item in user_input.split(",")]
    result = heap_sort(unsorted)
    print(f"{result} = {result}")