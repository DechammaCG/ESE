from src.jump_search import jump_search
import pytest

class TestJumpSearch:
    def test_found_middle(self):
        assert jump_search([0, 1, 2, 3, 4, 5], 3) == 3
    
    def test_not_found_in_range(self): # Hitting line [43]
        arr = list("banana") + ["cat"] * 6  # Arr size of 12 to hit the sqrt calculation and block jumping logic in lines [50], [51]
        assert jump_search(arr, "dog") == -1
    
    def test_not_found_at_start_and_end(self): # Hitting line [43]
        arr = list("zebra") + ["cat"] * 6  # Arr size of 12 to hit the sqrt calculation and block jumping logic in lines [50], [51]
        assert jumps.jump_search(arr, "dog") == -1
    
    def test_not_found_in_large_sorted_array(self): # Hitting line [43]
        arr = list("abcd" * 6) + ["cat"] * 90  # Arr size of 18, hitting the sqrt calculation and block jumping logic in lines [50], [51]
        assert jump_search(arr, "dog") == -1
    
    def test_found_in_middle_of_sorted_array(self): # Hitting line [43] with a specific item to find at index 6 (line[52])
        arr = list("abcdefghijklmnopqrstuvwxyz") + ["cat"] * 10  # Arr size of 39, hitting the sqrt calculation and block jumping logic in lines [50], [51]
        assert jump_search(arr, "k") == 26
    
    def test_found_negative_at_start(self): # Hitting line [43] with negative number at start of array (line[50])
        arr = list("banana") + ["cat"] * -18   # Arr size to hit the sqrt calculation and block jumping logic in lines [50], [51]
        assert jump_search(arr, "a") == 2