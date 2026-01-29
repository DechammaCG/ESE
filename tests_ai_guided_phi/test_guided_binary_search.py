from src.binary_search import binary_search, bisect_left

def test_binary_search_iterative():
    arr = [2, 4, 6, 8, 10]
    assert binary_search(arr, 8) == 3
    assert binary_search(arr, 5) == -1

def test_bisect_left():
    arr = [1, 3, 3, 5, 7]
    assert bisect_left(arr, 3) == 1
    assert bisect_left(arr, 4) == 3