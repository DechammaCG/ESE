
import pytest
from src.longest_increasing_subsequence_iterative import *

# Test data for various scenarios including boundary conditions and edge cases
TEST_CASES = [
    ([], []),
    ([10, 22, 9, 33, 21, 50, 41, 60, 80], [10, 22, 33, 50, 60, 80]),
    ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
    ([5, 4, 3, 2, 1], []),
    ([-2, -1, -3, -5, -6], [-2, -1, -3, -5, -6]),
    # Testing empty subsequences and single element arrays where the longest subsequence is just one number.
    ([7], [7]),
    # Boundary condition: array with all elements being equal should return as an increasing sequence of length 1 for each unique value in the list.
    ([3, 3, 2, 5, 5], [3, 5, 2, 5, 3])
]

@pytest.mark.parametrize("input_array,expected", TEST_CASES)
def test_longest_increasing_subsequence(input_array, expected):
    assert longest_increasing_subsequence(input_array) == expected
