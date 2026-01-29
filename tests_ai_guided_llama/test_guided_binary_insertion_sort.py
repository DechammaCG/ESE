from src.binary_insertion_sort import *

def test_14():
    assert binary_insertion_sort([0, 4, 1234, 4, 1]) == [0, 1, 4, 4, 1234]

def test_41():
    assert binary_insertion_sort([-10, -5, 0, 5]) == [-10, -5, 0, 5]

def test_42():
    assert binary_insertion_sort([]) == []

def test_43():
    assert binary_insertion_sort([-1, -2, -3]) == [-3, -2, -1]

def test_44():
    lst = ['d', 'a', 'b', 'e', 'c']
    assert binary_insertion_sort(lst) == ['a', 'b', 'c', 'd', 'e']

def test_45():
    import random
    collection = random.sample(range(-50, 50), 100)
    assert binary_insertion_sort(collection) == sorted(collection)

def test_47():
    import string
    collection = random.choices(string.ascii_letters + string.digits, k=100)
    assert binary_insertion_sort(collection) == sorted(collection)

def test_48():
    unsorted = [1, 2]
    assert binary_insertion_sort(unsorted) == [1, 2]

def test_49():
    unsorted = [-5, -2, -3]
    assert binary_insertion_sort(unsorted) == [-5, -3, -2]

def test_50():
    unsorted = [10, 7, 4, 1]
    assert binary_insertion_sort(unsorted) == [1, 4, 7, 10]

def test_52():
    unsorted = [0.5, 0.3, 0.2]
    assert binary_insertion_sort(unsorted) == [0.2, 0.3, 0.5]

def test_53():
    unsorted = [-10, -20, -30]
    assert binary_insertion_sort(unsorted) == [-30, -20, -10]

def test_54():
    unsorted = [1, 2, 3, 4, 5]
    assert binary_insertion_sort(unsorted) == [1, 2, 3, 4, 5]

def test_55():
    unsorted = [-10, -20, -30, -40, -50]
    assert binary_insertion_sort(unsorted) == [-50, -40, -30, -20, -10]

def test_56():
    unsorted = [10, 7, 4, 1, -3]
    assert binary_insertion_sort(unsorted) == [1, 4, 7, 10, -3]

def test_59():
    import random
    collection = random.sample(range(-50, 50), 100)
    unsorted = [random.choice(collection) for _ in range(20)]
    assert binary_insertion_sort(unsorted) == sorted(unsorted)

def test_60():
    import string
    collection = random.choices(string.ascii_letters + string.digits, k=100)
    unsorted = [random.choice(collection) for _ in range(10)]
    assert binary_insertion_sort(unsorted) == sorted(unsorted)

def test_61():
    unsorted = [1, 2]
    collection = [3, 4, 5, 6, 7]
    assert binary_insertion_sort(unsorted + collection) == sorted(unsorted + collection)

def test_62():
    unsorted = [1, 2, 3, 4, 5]
    collection = [-10, -20, -30]
    assert binary_insertion_sort(unsorted + collection) == sorted(unsorted + collection)

def test_63():
    import random
    collection = random.sample(range(-50, 50), 100)
    unsorted = [random.choice(collection) for _ in range(50)]
    assert binary_insertion_sort(unsorted) == sorted(unsorted)

def test_64():
    import string
    collection = random.choices(string.ascii_letters + string.digits, k=100)
    unsorted = [random.choice(collection) for _ in range(20)]
    assert binary_insertion_sort(unsorted) == sorted(unsorted)

def test_65():
    unsorted = [1, 2]
    collection = [3, 4, 5, 6, 7]
    collection.append(10)
    assert binary_insertion_sort(unsorted + collection) == sorted(unsorted + collection)

def test_66():
    import random
    collection = random.sample(range(-50, 50), 100)
    unsorted = [random.choice(collection) for _ in range(20)]
    collection.extend([random.choice(collection) for _ in range(30)])
    assert binary_insertion_sort(unsorted + collection) == sorted(unsorted + collection)