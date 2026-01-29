from src.binary_search import *

def test_bisect_left():
    assert bisect_left([1, 2, 3, 4, 5], 3) == 2
    assert bisect_left([1, 2, 3, 4, 5], 6) == 5
    assert bisect_left([], 0) == 0

def test_bisect_right():
    assert bisect_right([1, 2, 3, 4, 5], 3) == 4
    assert bisect_right([1, 2, 3, 4, 5], 6) == 5
    assert bisect_right([], 0) == 0

def test_insort_left():
    collection = [1, 2, 3]
    insort_left(collection, 4)
    assert collection == [1, 2, 3, 4]

def test_insort_right():
    collection = [1, 2, 3]
    insort_right(collection, 4)
    assert collection == [1, 2, 3, 4]

def test_binary_search():
    collection = [0, 5, 7, 10, 15]
    assert binary_search(collection, 10) == 3
    assert binary_search(collection, 15) == 4
    assert binary_search(collection, 20) == -1

def test_binary_search_std_lib():
    collection = [0, 5, 7, 10, 15]
    assert binary_search_std_lib(collection, 10) == 3
    assert binary_search_std_lib(collection, 15) == 4
    assert binary_search_std_lib(collection, 20) == -1

def test_binary_search_with_duplicates():
    collection = [0, 5, 7, 10, 15, 15, 15]
    result = binary_search_with_duplicates(collection, 15)
    assert len(result) == 3
    assert binary_search_with_duplicates(collection, 20) == []

def test_binary_search_by_recursion():
    collection = [0, 5, 7, 10, 15]
    assert binary_search_by_recursion(collection, 10) == 3
    assert binary_search_by_recursion(collection, 15) == 4
    assert binary_search_by_recursion(collection, 20) == -1

def test_exponential_search():
    collection = [0, 5, 7, 10, 15]
    assert exponential_search(collection, 10) == 3
    assert exponential_search(collection, 15) == 4
    assert exponential_search(collection, 20) == -1

def test_searches():
    for search in searches:
        result = search([0, 5, 7, 10, 15], 10)
        assert result != -1

if __name__ == "__main__":
    test_bisect_left()
    test_bisect_right()
    test_insort_left()
    test_insort_right()
    test_binary_search()
    test_binary_search_std_lib()
    test_binary_search_with_duplicates()
    test_binary_search_by_recursion()
    test_exponential_search()
    test_searches()