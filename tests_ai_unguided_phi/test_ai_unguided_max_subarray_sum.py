
import pytest
from src.max_subarray_sum import *

def test_max_subarray_sum():
    
    # Test with a simple array of positive numbers and negative number, expecting the largest subarray sum to be returned from all elements or empty subset respectively based on allow_empty_subarrays parameter passed. 
    nums = [10, -2]
    assert max_subarray_sum(nums) == 10
    
    # Test with an array of negative numbers except zero where the largest sum should be from empty subset or no subarray if not allowing null sums as per allow_empty_subarrays parameter.
    nums = [-2, -3]
    assert max_subarray_sum(nums) == 0 and max_subarray_sum(nums, True) == float("-inf")  
    
    # Test with an array containing only one element where the result should be that single value regardless of allow_empty_subarray parameter. The test cases are not expected to fail as there is no ambiguity in such a situation. 
    nums = [2]
    assert max_subarray_sum(nums) == 2 and max_subarray_sum(nums, False) == float("-inf")  
    
    # Test with an array of all negative numbers where the result should be zero as per allow_empty_subarray parameter. As no subarray here would give us positive sum without including empty subset in consideration due to presence of only negatives and not being able pick 0 value explicitly, hence we expect return for non-allowance is float("-inf").
    nums = [-2, -3]
    assert max_subarray_sum(nums) == 0 and max_subarray_sum(nums, True) != float("-inf")  
    
    # Test with an array containing all zero values where the result should be equal to sum of zeros regardless if allowance for empty subarray is present or not. As there are no negative numbers in this case and hence having possibility either including whole length elements' value as valid sum, thus independent on whether allowing null sums or taking minimum among 0 & (sum - num), the result should be zero always which equals to array itself
    test_arr = [0] * 100     #Test with large zeros list. Here no difference in behavior can arise between passing True and False as parameters for allowance of empty subset case, thus both tests are needed to validate implementation against edge cases where input is not just simple negative or positive values but also all zero array
    assert max_subarray_sum(test_arr) == 0 and max_subarray_sum(test0] = -2
    
    # Test with an empty list as the source data, here there's no subarray to consider for summing even without allowing null sums. As per function definition only expected return of float("-inf") in this case hence we test explicitly checking if our implementation returns same behavior when handling such edge cases which would not be tested otherwise due being so trivial and obvious
    assert max_subarray_sum([], False) == float("-inf") 
    
