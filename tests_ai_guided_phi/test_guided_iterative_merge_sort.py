from src.iterative_merge_sort import iter_merge_sort

def test_line_36():
    assert iter_merge_sort([5]) == [5]

def test_lines_59_to_64():
    input_list = list(range(10))  # Creates a list with elements from 0 to 9, hitting lines 59-64.
    sorted_list = iter_merge_sort(input_list)
    assert all(sorted_list[i] <= sorted_list[i + 1] for i in range(len(sorted_list) - 1))