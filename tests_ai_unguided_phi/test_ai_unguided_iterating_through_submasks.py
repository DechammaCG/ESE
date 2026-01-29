
import pytest
from src.iterating_through_submasks import *

@pytest.mark.parametrize("input_value,expected", [
    (3, [0b11, 0b10, 0b01]),
    (-2, pytest.raises(AssertionError)),
    ("string", pytest.raises(TypeError))
])
def test_list_of_submasks(input_value, expected):
    if isinstance(expected, type) and issubclass(expected, Exception):
        with pytest.raises(expected):
            list_of_submasks(input_value)
    else:
        assert sorted(list_of_submasks(int(input_value))) == expected
