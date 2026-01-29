from src.exchange_sort import *

def test_exchange_sort():
    assert exchange_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert exchange_sort([-1, -2, -3]) == [-3, -2, -1]
    assert exchange_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert exchange_sort([0, 10, -2, 5, 3]) == [-2, 0, 3, 5, 10]
    assert exchange_sort([]) == []
    assert exchange_sort([1, 1, 1, 1, 1]) == [1, 1, 1, 1, 1]

def test_empty_input():
    assert exchange_sort(None) == None
    assert exchange_sort(123) == 123

def test_type_error():
    with pytest.raises(TypeError):
        exchange_sort([1, 2, 'a'])

def test_non_list_input():
    with pytest.raises(TypeError):
        exchange_sort('123')
    with pytest.raises(TypeError):
        exchange_sort(123)

def test_negative_numbers():
    assert exchange_sort([-5, -4, -3]) == [-5, -4, -3]
    with pytest.raises(ValueError):
        exchange_sort([1, 2, -3])

def test_duplicate_numbers():
    assert exchange_sort([1, 2, 2, 3, 3]) == [1, 2, 2, 3, 3]

def test_large_input():
    large_list = list(range(10000))
    assert exchange_sort(large_list) == sorted(large_list)

def test_unsorted_input():
    unsorted_list = [5, 4, 3, 2, 1]
    assert exchange_sort(unsorted_list) == sorted(unsorted_list)

if __name__ == "__main__":
    user_input = input("Enter numbers separated by a comma:\n").strip()
    unsorted = [int(item) for item in user_input.split(",")]
    print(exchange_sort(unsorted))