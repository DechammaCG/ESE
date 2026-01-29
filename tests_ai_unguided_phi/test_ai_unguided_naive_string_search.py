
import pytest
from src.naive_string_search import naive_pattern_search

def test_naive_pattern_search():
    assert naive_pattern_search("ABCDEFG", "DE") == [3]
    
    # Testing multiple occurrences of the pattern within a string
    result = naive_pattern_search("ABAAABCDBBABCDDEBCABC", "ABC")
    expected = [2, 5, 14]
    assert result == expected, f"Expected {expected}, got {result}"
    
    # Testing an empty string as the mainString and pattern with non-empty substrings within it should return no matches
    assert naive_pattern_search("", "ABC") == []
    
    # Testing a longer patter matching multiple times in succession at different starting points, including edge cases near start/end of strings 
    s = 'ABCDABCDEBC' * 10   # A repeating pattern for better coverage
    assert naive_pattern_search(s, "CDEF") == []
    
    # Testing the mainString contains no instances of patter should return empty list
    assert naive_pattern_search("ABCDABCDEBC", "") == []
    
    # Test with Unicode characters in strings 
    unicode_test = 'ABÇDEG' + 'ABÇDEG' * 10   # Repeating pattern for better coverage including edge cases of special chars at starting/ending positions
    assert naive_pattern_search(unicode_test, "CDE") == []
    
    # Test with empty string as the mainString and non-empty substring within it should return no matches (negative test case) 
    assert naive_pattern_search("", "ABC") == []
    
    # Special character at start/end of pattern, expecting match near end or beginning of string respectively.  
    s = 'A' * 10 + '#ABCD#' 
    expected = [9]
    assert naive_pattern_search(s, "#ABC") == expected, f"Expected {expected}, got {naive_pattern_search(s, "#ABC")}"    

test_naive_pattern_search()
