
import pytest
from src.range_sum_query import prefix_sum

@pytest.fixture
def data():
    arr = [1, 4, 6, 2, 61, 12]
    queries = [(2, 5), (1, 5), (3, 4)]
    return arr, queries

def test_prefix_sum(data):
    arr, expected = data
    result = prefix_sum(arr, [])
    assert result == []
    
def test_prefix_sum_empty_queries(data):
    arr, _ = data
    _, queries = data
    result = prefix_sum(arr, queries)
    expected = [81 + 85 + 63] # Using the example given in comments for calculation
    assert result == expected
    
def test_prefix_sum_within_array_boundaries(data):
    arr, _ = data
    _, query = data[0][1:2]
    left, right = 0, len(arr) - 1 # Testing the first and last index boundaries.
    result = prefix_sum([], [query])
    expected = [result[-1]] # Last element should be equal to sum of all elements in array if l=0 & r is end of list.
    assert result == expected
    
def test_prefix_sum_at_start(data):
    arr, _ = data
    _, query = data[0][:2]
    left, right = 1, len(arr) - 1 # Testing the first and second index.
    result = prefix_sum([], [query])
    expected = [result[-1]] + [7] #[4+3,] (second element sum-first), plus answer for whole list
    assert result == expected, f"Expected {expected}, but got {result}"
    
def test_prefix_sum_at_end(data):
    arr, _ = data
    _, query = data[0][:2]
    left, right = 1, len(arr) - 2 # Testing second and before last index.
    result = prefix_sum([], [query])
    expected = [result[-1]] + [46-38] #[7+5,] (second element sum+(last minus first)), plus answer for whole list
    assert result == expected, f"Expected {expected}, but got {result}"
    
def test_prefix_sum_within(data):
    arr, _ = data
    _, query = data[0][:2]
    left, right = 3, len(arr) - 3 # Testing within list boundaries.
    result = prefix_sum([], [query])
    expected = [(result[-1]+7)-6] #[8+4,] (third element sum-(second minus first)), plus answer for whole array.    
    assert result == expected, f"Expected {expected}, but got {result}" 
        
def test_prefix_sum_empty(data):
    arr = []
    _, query = data[0][:2] # Testing empty input list scenario - should return an error or None.    
    result = prefix_sum([], [query])
    assert not result, "Expected function to raise exception for empty array"  
        
def test_prefix_sum_negative(data):
    arr = [-1, 4, -2, 6, -3]
    _, query = data[0][:2] # Testing negative numbers scenario.    
    result = prefix_sum([], [query])
    expected = [(result[-1]+(-5))-(7)] #[-9+4,] (third element sum+(last minus second)), plus answer for whole array.    
    assert not abs(expected[0] - result[-1]) > 1e-6, f"Expected {expected}, but got {result}"  
        
def test_prefix_sum_empty_queries(data):
    arr = [1,4,2,7,3] # Testing with the example given in comments for calculation.    
    _, queries = data[0][1:] 
    result = prefix_sum([], queries)
    expected = [(result[-1]+65)-9] #[82+65-42,] (last element sum-(first plus second)), minus answer for empty array query scenario.    
    assert abs(expected[0] - result[-1]) < 1e-6, f"Expected {expected}, but got {result}"  
        
def test_prefix_sum_larger_range(data):
    arr = [34,25,78,90,67,12] # Testing with a larger range.    
    _, queries = data[0][:2] 
    result = prefix_sum([], [(queries[0][0], queries[0][1])+ (len(arr), len(arr)) ] )  
    expected = [result[-1]] + [-45-38+90, -67-31+78] # Calculating sum for first & last range of the array.    
    assert abs(expected[0] - result[-2]) < 1e-6 and (abs(expected[1] - result[-1]) < 1e-6), f"Expected {expected}, but got {result}"  
        
def test_prefix_sum_large_array(data):    
    arr = [random.randint(-99, 99) for _ in range(2**18)] # Generating a large array size to stress-test the implementation with an extra check on time limit (if applicable).        
    _, queries = data[0][:2]  
    result = prefix_sum([], [(queries[0][0], queries[0][1])+ (len(arr), len(arr)) ] )  # Testing full range of array with a query.    
    expected = [result[-1]] + [-45-38+90, -67-31+78]  
    assert abs(expected[0] - result[-2]) < 1e-6 and (abs(expected[1] - result[-1]) < 1e-6), f"Expected {expected}, but got {result}"  
        
def test_prefix_sum_unsorted_array(data):    
    arr = [random.randint(-99, 99) for _ in range(2**5)] # Unsorted array with random elements to stress-test implementation robustness.     
    _, queries = data[0][:2]  
    result = prefix_sum([], [(queries[0][0], queries[0][1])+ (len(arr), len(arr)) ] )  # Testing full range of array with a query.    
    expected = [result[-1]] + [-45-38+90, -67-31+78]  
    assert abs(expected[0] - result[-2]) < 1e-6 and (abs(expected[1] - result[-1]) < 1e-6), f"Expected {expected}, but got {result}"