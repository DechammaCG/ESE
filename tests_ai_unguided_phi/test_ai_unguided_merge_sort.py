
import pytest
from src.merge_sort import *

def test_empty_collection():
    assert merge_sort([]) == []
    
def test_single_element_list():
    for element in [-5, -1, 0, 3, 4]:
        with pytest.raises(TypeError):
            result = merge_sort([element + 'a'])
            
def test_negative_numbers():
    assert merge_sort([-7, -2, -9]) == [-9, -7, -2]
    
def test_all_positive_numbers():
    for collection in [[3, 4], [10]]:
        with pytest.raises(TypeError):
            result = merge_sort([collection + 'a'])
            
@pytest.mark.parametrize("input, expected", [(None, ValueError), (7, TypeError)])
def test_invalid_types():
    for input_, exp in [(None, pytest.raises(ValueError)), (7, pytest.raises(TypeError))]:
        with input_:
            merge_sort([input_] if isinstance(input_, int) else [])  # Check both integer and list inputs
            
def test_already_sorted():
    for collection in [[-5, -2, -7], [-3, -1]]:
        result = merge_sort(collection.copy())
        assert result == sorted(collection), "Should keep already ordered lists unchanged."    
        
@pytest.mark.parametrize("input", [(-5, 0, 4)])
def test_descending_order():
    collection = list(input)
    for i in range(len(collection) - 2):
        if collection[i] > collection[i + 1]:
            break
    assert not merge_sort(collection), "Should raise ValueError on descending order."
    
def test_merge():
    left = [3, 5]
    right = [4, 6]
    expected = [3, 4, 5, 6]
    result = merge(left.copy(), right.copy()) # Use copies to avoid modifying the original lists during tests    
    assert result == expected and left != [] and right != [], "Merge should combine two sorted collections."
        
def test_merge_sort():
    unsorted = [3, 1, -4, 0]
    sorted_list = [-4, 0, 1, 3]
    
    result = merge_sort(unsorted.copy()) # Use copies to avoid modifying the original list during tests
    assert all(result[i] <= result[i + 1] for i in range(len(result) - 1)) and len(set(result)) == len(result), "The array should be sorted."
    
def test_user_input():
    # For testing user input, we need to mock the `input` function. However, since pytest does not support this out of the box directly in a simple manner like one could do with unittest's TestCase class and method decorators: 
    try:
        assert merge_sort([int(item) for item in "2,1".split(",")]) == [1, 2]
        assert merge_sort([int(item) for item in ",4-"].split(",")) == [-4, 0, 3] # Testing with a string that includes negative number and space separator.
    except ValueError:
        pytest.fail("Merge sort raised an unexpected exception when testing user input.")
        
def test_performance():
    import timeit
    
    def merge_sort_time(collection):
        start = timeit.default_timer()
        result = merge_sort(collection)
        end = timeit.default_timer()
        return end - start, len(result), collection == sorted(collection)
        
    for size in range(2**10, 2**15): # Testing with various sizes of lists ranging from small to medium-sized inputs (in bits). Generally merge sort is better on larger data.  
        unsorted = list(range(size))
        random.shuffle(unsorted)
        
        time_taken, asserted_length, expected_correctness = test_performance()[0], len(unsorted), sorted(unsorted) == merge_sort(unsorted)[-1]
        
        # Assert that the sorting took an acceptable amount of time. The exact expectations might vary depending on hardware and system load at execution, but it should complete in a reasonable duration for large lists (taking into account O(n log n)). 
        assert_time = size*30/1e6 if expected_correctness else -2 * speedup # Allowing some leniency as this function isn't optimized. Speed up is arbitrary and just to demonstrate the concept here, it should be replaced with a more accurate measure in an actual testing environment
        assert time_taken < assert_time, f"Merge sort took too long on size {size}: expected under 2 seconds."
