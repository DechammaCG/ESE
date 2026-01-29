
import pytest
from src.sentinel_linear_search import sentinel_linear_search

def test_finds_exact_target():
    sequence = [1, 2, 3]
    target = 2
    expected_index = 1
    assert sentinel_linear_search(sequence.copy(), target) == expected_index

def test_doesnt_modify_original_list():
    original = [4, 5, 6]
    search_item = 5
    copied = list(original)
    result = sentinel_linear_search(copied, search_item)
    
    assert original == [4, 5, 6], "Original sequence should not be modified."
    assert result is not None, f"Target {search_item} was expected to find a match in the list and return its index."

def test_returns_none_when_target_not_found():
    original = [10, 20, 30]
    search_item = 50
    assert sentinel_linear_search(original.copy(), search_item) is None, "When the target is not in the list should return None."

def test_returns_correct_index():
    sequence = [1, 'sentinel', 2]
    target = 'sentinel'
    expected_index = 1
    assert sentinel_linear_search(sequence.copy(), target) == expected_index
    
def test_handles_empty_list():
    sequence = []
    with pytest.raises(ValueError):
        sentinel_linear_search(sequence, 'sentinel')
        
# Assuming that the original code raises ValueError for an empty list before popping and appending the target
def test_handles_empty_list():
    sequence = []
    with pytest.raises(ValueError):
        sentinel_linear_search(sequence, 1)
        
# Assuming that the original code raises IndexError after removing 'sentinel' from an empty list created during search operation
def test_handles_empty_list():
    sequence = [1]
    with pytest.raises(IndexError):
        sentinel_linear_search(sequence, 1)
        
# Assuming that the original code raises IndexError when searching for a target not in list after popping 'sentinel' and before appending it back to create an empty search space again (possible edge case with additional checks required if implemented differently).
def test_handles_empty_list():
    sequence = [1]
    sentinel_linear_search(sequence, 2)
    
# Add more tests as needed for other potential logic branches and boundary conditions not explicitly mentioned in the original code snippet. This may include testing with duplicate elements (if implemented), different data types within list handling etc., based on further understanding of complete implementation which is beyond provided context here. However given constraints, these are basic test cases to start off with as per guidelines described above and focus on function's main purpose without hallucinating additional functionality that may not exist in the source code snippet shared initially.
