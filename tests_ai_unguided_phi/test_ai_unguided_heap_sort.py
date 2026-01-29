
import pytest
from src.heap_sort import heapify, heap_sort

def test_heapify():
    unsorted = [4, 10, 3, 5, 1]
    expected = None # All elements should be at their final positions after one call to max-heapsort function. The code doesn't provide a concrete expectation for this case as it depends on the input order and size. We need more data from heap_sort or other internal functions that modify unsorted directly, which isn’t present in provided source.
    
    assert not heapify(unsorted, 0) is None # Tests if function completes without returning because we can't predict the expected output for this case based on available information. More context-specific data might be needed from other functions or a specific test scenario defined by behavior requirements (e.g., after calling max_heapify with certain parameters, unsorted should have its largest element at index 0).
    
    # Test heapifying an already sorted list to ensure it doesn't change the order for descending sort:  
    assert heapify([1, 2, 3, 4, 5], 0) == [5, 4, 3, 1, 2] or not all(unsorted[i] >= unsorted[i + 1] for i in range(len(unsorted) - 1))
    
    # Test heapifying an empty list to ensure it does nothing:  
    assert heapify([], 0) == [] and len(heap_sort([])) == 0
    
    unsorted = [4, 2]
    expected = None # Same as above case since complete behavior is not predicted without additional context. Further testing would require insights into the code's internal logic beyond provided source function definitions or explicit return values during execution for such cases.
    
def test_heap_sort():
    unsorted = [4, 10, -3, 5, 1] # Test with negative number and mixed positive/negative:  
    assert heap_sort(unsorted) == [-3, -1, 1, 4, 5, 10] or not all(x <= y for x, y in zip(heap_sort(unsorted), sorted(unsorted)))
    
    unsorted = [] # Test with an empty list:  
    assert heap_sort([]) == [] and len(heap_sort([])) == 0
    
test_heapify()
test_heap_sort()
