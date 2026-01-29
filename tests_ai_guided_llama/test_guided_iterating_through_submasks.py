from src.iterating_through_submasks import *

def test_list_of_submasks_positive_integer():
    assert list_of_submasks(1) == [0]

def test_list_of_submasks_two_power_of_two():
    assert list_of_submasks(2) == [0, 1]

def test_list_of_submasks_multiple_bitset():
    assert list_of_submasks(7) == [0, 1, 3, 5, 7]

def test_list_of_submasks_large_number():
    assert list_of_submasks(255) == [0, 1, 2, ..., 254]

def test_list_of_submasks_single_bitset():
    assert list_of_submasks(8) == [0, 1, 2, 4, 5, 6, 7]

def test_list_of_submasks_binary_string_representation():
    assert list_of_submasks(12) == [0, 1, 3, 4, 5, 10, 11]

def test_list_of_submasks_must_return_list():
    result = list_of_submasks(16)
    assert isinstance(result, list)

def test_list_of_submasks_mask_input_type_error():
    with pytest.raises(AssertionError):
        list_of_submasks("123")

def test_list_of_submasks_zero_mask_output():
    assert list_of_submasks(0) == []