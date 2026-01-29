from src.longest_increasing_subsequence_iterative import *
import pytest

@pytest.mark.parametrize("input_array, expected_output", [
    ([10, 22, 9, 33, 21, 50, 41, 60, 80], [10, 22, 33, 50, 60, 80]),
    ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
    ([5, 4, 3, 2, 1], [1]),
    ([], []),
    ([10], [10])
])

def test_longest_subsequence(input_array: list[int], expected_output: list[int]):
    assert longest_subsequence(input_array) == expected_output

def test_longest_subsequence_empty():
    with pytest.raises(TypeError):
        longest_subsequence([])

def test_longest_subsequence_invalid_input():
    with pytest.raises(TypeError):
        longest_subsequence("123456")

@pytest.mark.parametrize("input_array", [[-1, -2], [0, 1]])
def test_longest_subsequence_edge_cases(input_array: list[int]):
    assert len(longest_subsequence(input_array)) > 0