
import pytest
from src.double_linear_search_recursion import *

@pytest.fixture
def sample_lists():
    return [
        ([0, 2, 4, 6, 8], 4),
        ([1, 3, 5, 7, 9], 5),
        ([-1, -3, -5, -7, -9], -9),
        ([], None),
        ([0], 0)
    ]

def test_search():
    for input_list, expected in sample_lists:
        with pytest.raises(ValueError):
            search([1,2,3], 'a')
        
        assert search(input_list[:-1] + [expected], *sample_lists[-1][1:]) == expected - 1
