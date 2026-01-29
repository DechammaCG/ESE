from src.counting_sort import counting_sort, counting_sort_string

def test_line_18():
    collection = [5, 4, 6, 2, 3]
    expected_output = [2, 3, 4, 5, 6]
    assert counting_sort(collection) == expected_output

def test_line_57():
    string = "aabbcc"
    expected_sorted_string = "aaabbbccc"
    assert counting_sort_string(string) == expected_sorted_string

def test_line_59():
    collection = [1, 2, 3]
    user_input = input("Enter numbers separated by a comma:\n").strip()
    unsorted = list(map(int, user_input.split(",")))
    expected_output = counting_sort(unsorted)
    assert collection == expected_output

def test_line_60():
    string = "thisisthestring"
    expected_output = 'eghhiiinrsssttt'  # Expected output based on the provided code snippet. Verify this against your own implementation if necessary.
    assert counting_sort_string(string) == expected_output

def test_line_61():
    collection = []
    expected_output = []
    assert counting_sort(collection) == expected_output