
import pytest
from src.binary_insertion_sort import binary_insertion_sort

# Test data and expected results for various scenarios
data_for_tests = [
    ([], []),
    ([1, 2, 3], [1, 2, 3]),
    ([3, 1, 2], [1, 2, 3]),
    (["a", "d"], ["a", "d"]),
    (["z", "b"], ["b", "z"]),
    ([5, -3, 0, 2], [-3, 0, 2, 5]),
]

@pytest.mark.parametrize("collection, sorted_result", data_for_tests)
def test_binary_insertion_sort(collection, sorted_result):
    assert binary_insertion_sort(list(collection)) == sorted_result

# Test for empty list input edge case
def test_empty_list():
    with pytest.raises(ValueError):
        _ = [binary_insertion_sort([])]  # should raise ValueError due to incorrect type (int) in the unsorted array

if __name__ == "__main__":
    data_for_manual_tests = [[], [-1, -2, 3], ["z", "b"], [5, -3, 0, 2]]
    
    for user_input in data_for_manual_tests:
        try:
            unsorted = [int(item) for item in user_input] if isinstance(user_input[0], int) else list(user_input)
            result = binary_insertion_sort(unsorted)
            print(f"{result = }")
        except ValueError:
            print("Invalid input. Please enter valid integers separated by commas.")
