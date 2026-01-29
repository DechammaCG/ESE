
import pytest
from src.is_isogram import *

def test_is_isogram():
    assert is_isogram("tree") == True, "Test for a simple non-palindrome string"
    assert is_isogram("tree^") != True, "Should raise ValueError due to special character presence."
    
    with pytest.raises(ValueError):
        _ = is_isogram("tree!")  # Should contain the expected exception because of non-alphabetic characters
        
    assert is_isogram("Uncopiable!") == True, "Test for a proper case insensitive and special character string"    
    assert not is_isogram("Uncopyrightable.") != True  # Trailing period should be ignored in this definition of an isogram. Needs clarification from the code creator if periods are to always raise ValueError or only affect non-alphabetic characters as per current implementation.
    
    assert not is_isogram("Ambidextrously") == True, "Test for a proper case insensitive and special character string with repeated letters."
