import pytest
from src.range_sum_query import prefix_sum

class TestRangeSumQuery:
    def test_standard_queries(self):
        # Based on the example in the docstring
        arr = [1, 4, 6, 2, 61, 12]
        queries = [(2, 5), (1, 5), (3, 4)]
        # The docstring explicitly states this should return [81, 85, 63]
        assert prefix_sum(arr, queries) == [81, 85, 63]