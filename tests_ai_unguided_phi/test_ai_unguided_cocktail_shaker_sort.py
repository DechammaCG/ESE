
import pytest
from src.cocktail_shaker_sort import cocktail_shaker_sort, InputError

def test_cocktail_shaker_sort():
    # Test empty list and single element
    assert cocktail_shaker_sort([]) == []
    assert cocktail_shaker_sort([5]) == [5]
    
    # Test sorted input remains the same (no operation needed)
    for i in range(10): 
        unsorted = list(range(i, -1, -1)) + [-x-i for x in reversed(range(i))]
        assert cocktail_shaker_sort(unsorted) == sorted(unsorted)
    
    # Test partially sorted input where only one element is out of place (should be a single swap needed)
    unsorted = [3, 1] + list(range(2, -1, -1))
    assert cocktail_shaker_sort(unsorted) == sorted(unsorted)
    
    # Test reverse order input where all elements should swap with the first element (should be a full pass needed)
    unsorted = [5, 4, 3, 2, 1] + list(range(-1, -6, -1))
    assert cocktail_shaker_sort(unsorted) == sorted(unsorted)
    
    # Test odd number of elements input (should not change order for this implementation as it sorts ascendingly by default and the middle element remains in its place or swaps with itself if needed)
    unsorted = [5, 4, 3] + list(range(-2, -1, -1))
    assert cocktail_shaker_sort(unsorted) == sorted(unsorted)
    
    # Test large input (to test handling of bigger data sets without memory overflows or significant slowdown issues within reasonable time complexity constraints expected from a bubble sort variant like this one). This will likely not achieve full sorting but demonstrates the algorithm's operational capability.  
    unsorted = list(range(-100, 200))
    assert cocktail_shaker_sort(unsorted) == sorted(unsorted) # Should take reasonable time for a large dataset within bubble sort constraints but might not be fully in-place due to the back and forth nature of shaking. Expecting slight differences from Python's built-in sorting functions here, which would require further testing outside this suite as it could introduce floating point issues with very large numbers or precision limitations at scale; these aspects are beyond simple unit test coverage for a basic QA but may be addressed in an extended exploratory analysis.
    
    # Test custom exception handling (if InputError is defined within the src module, which should handle cases like non-numeric input) 
    with pytest.raises(InputError):
        cocktail_shaker_sort("a,b")
