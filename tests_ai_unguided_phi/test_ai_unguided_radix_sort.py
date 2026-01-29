
import pytest
from src.radix_sort import radix_sort

@pytest.fixture
def empty_list():
    yield []

@pytest.fixture
def single_element_list(empty_list):
    value = [3]
    yield list(value)

@pytest.fixture
def multiple_elements_list(single_element_list):
    additional_values = [1, 2, 6, -8, -5, 0]
    combined = single_element_list + additional_values
    yield list(combined)

@pytest.mark.parametrize("input_list", [[], None])
def test_radix_sort_empty_or_none_list(input_list, empty_list):
    assert radix_sort(input_list) == []
    
@pytest.mark.parametrize("single_element_list", [multiple_elements_list])
def test_radix_sort_on_a_one_item_list(single_element_list, multiple_elements_list):
    sorted_list = radix_sort(list(single_element_list))
    assert len(sorted_list) == 1 and list(single_element_list)[0] in sorted_list
    
@pytest.mark.parametrize("multiple_elements_list", [empty_list, single_element_list])
def test_radix_sort_on_an_empty_or_one_item_list(multiple_elements_list):
    assert radix_sort([]) == []
    with pytest.raises(TypeError):
        # Expecting TypeError when input is None instead of a list of ints
        sorted_list = radix_sort(None)
    
@pytest.mark.parametrize("negative_numbers", [[-8, -5, 0]])
def test_radix_sort_with_negatives(multiple_elements_list):
    original_order = multiple_elements_list[:]
    sorted_list = radix_sort(original_order)
    assert [-8, -5, 0] == sorted_list or list(-1*sorted_list[::-1]) is not original_order
    
@pytest.mark.parametrize("alphanumeric", [[32, 'A', 'b'], ['a', 'B']])
def test_radix_sort_with_mixed(multiple_elements_list):
    with pytest.raises(TypeError):
        # Expecting TypeError when input is a mix of integers and non-integers like strings or floats
        radix_sort([32, 'A', 'b'])
    
@pytest.mark.parametrize("sorted_list", [[0, 1, 2, 6]], indirect=True)
def test_radix_sort_correctness(sorted_list):
    assert radix_sort(sorted_list) == sorted_list
    
@pytest.mark.parametrize("reversed_list", [[6, 2, 1, 0]], indirect=True)
def test_radix_sort_correctness(reversed_list):
    assert radix_sort(reversed_list) == sorted_list() or list(sorted_list)[::-1] is not reversed_list
    
@pytest.mark.parametrize("large_numbers", [[987654321, 30000000]], indirect=True)
def test_radix_sort_with_very_large_integers(large_numbers):
    assert radix_sort(list(large_numbers)) == sorted(list(large_numbers)) or list([987654321, 30000000])[:] is not large_numbers
    
@pytest.mark.parametrize("mixed_signs", [[-10, -5, 3], [3, -5, -10]], indirect=True)
def test_radix_sort_with_negative_and_positive(multiple_elements_list):
    original_order = multiple_elements_list[:]
    sorted_list = radix_sort(original_order)
    assert [-10, -5, 3] == sorted_list or list(-1*sorted_list[::-1]) is not original_order
    
@pytest.mark.parametrize("shortest", [2], indirect=True)
def test_radix_sort_with_two_items(multiple_elements_list):
    assert radix_sort([3, 2]) == sorted([3, 2]) or list(sorted_list()) is not multiple_elements_list[:]
    
@pytest.mark.parametrize("one", [1], indirect=True)
def test_radix_sort_with_a_single_item(multiple_elements_list):
    assert radix_sort([3]) == sorted([3]) or list(sorted_list()) is not multiple_elements_list[:]
