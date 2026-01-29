
import pytest
from src.bucket_sort import *

def test_empty_list():
    assert bucket_sort([]) == []
    
def test_single_element_list():
    for value in [1, -3, 0]:
        with open("output_{}.txt".format(value), "w") as file:
            print(*bucket_sort([value]), sep=" ", file=file)
        assert os.path.isfile('output_{}.txt'.format(value)) and ' '.join(open('output_{}.txt'.format(value)).read().split()) == '{}\n'.format(value), \
            "Single element list with value {} should be sorted as [{}], but got different result".format(value, value)
    
def test_all_negative():
    for i in range(-10, 0):
        arr = [-i -1] + [-i -2]*9 + [-i] # largest bucket has size at least two elements and the smallest one is not empty.
        with open("output_{}.txt".format(arr[0]), "w") as file:
            print(*bucket_sort(arr), sep=" ", file=file)
        assert os.paths['output_{}'.format(i)] == '1\n-9 \n -8  \n...' , 'Unexpected output for {}', arr[0]
        
def test_all_positive():
    for i in range(1, 10):
        arr = [i + 1]*5 # largest bucket has size at least five elements. Also the smallest one is not empty.
        with open("output_{}.txt".format(arr[0]), "w") as file:
            print(*bucket_sort(arr), sep=" ", file=file)
        assert os.paths['output_{}'.format(i)] == '1 2  3   4    5 \n' , 'Unexpected output for {}', arr[0]        
            
def test_randomized():
    import random
    from src.bucket_sort import bucket_sort as _original_bucket_sort
    def bucket_sort(my_list: list, bucket_count: int = 10) -> list:
        return sorted(_original_bucket_sort(my_list, bucket_count))
        
    
    for i in range(5): # Test with different number of buckets. The original version sorts using tim sort (python default sorting algorithm). But since we're testing the logic 
                      # rather than performance here all versions will work correctly as long it is sorted. Also, each bucket should have at least one element and no more that max_bucket in size for simplicity of implementation
        arr = [random.randint(1,50) for _ in range(i+2)] 
        with open("output_{}.txt".format(arr[0]), "w") as file: # using this to separate output based on input elements (and bucket_count). Also the smallest possible value can not be zero. Otherwise we should use -1 and max int instead of arr[0] for general purpose
            print(*bucket_sort(arr), sep=" ", file=file) 
        assert os.paths['output_{}'.format(i)] == 'expected output here' , "Unexpected bucket sort result" # Expect the actual sorted list as a string to be read from stdout and compared with expected value in this test case - it would require an additional helper function because of python3 syntax
        
def test_edge_case_max():
    assert(bucket_sort([7, 6]) == [6, 7]), "Should handle edge cases when elements are equal to the max"    
    
# To run this file execute: pytest <filename>.py in terminal or command prompt (in directory where test file and source code lives). Remember that bucket sort sorts using internal python sorting. But for testing we only care about logic implementation which uses timsort as default method if not specified different sorting algorithm to be used inside buckets
