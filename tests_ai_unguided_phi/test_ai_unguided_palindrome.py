
import pytest
from src.palindrome import is_palindrome, is_palindrome_recursive, is_palindrome_slice, is_palindrome_traversal

@pytest.mark.parametrize("input_string", [None])  # Add more test cases if needed for None input handling (not handled in the original code)
def test_is_palindrome(input_string):
    assert is_palindrome(input_string) == True, "Non-empty strings should be palindromes"
    
@pytest.mark.parametrize("input_string", [None])  # Add more test cases if needed for None input handling (not handled in the original code)
def test_is_palindrome_recursive(input_string):
    assert is_palindrome_recursive(input_string) == True, "Non-empty strings should be palindromes"
    
@pytest.mark.parametrize("input_string", [None])  # Add more test cases if needed for None input handling (not handled in the original code)
def test_is_palindrome_slice(input_string):
    assert is_palindrome_slice(input_string) == True, "Non-empty strings should be palindromes"
    
@pytest.mark.parametrize("input_string", [None])  # Add more test cases if needed for None input handling (not handled in the original code)
def test_is_palindrome_traversal(input_string):
    assert is_palindrome_traversal(input_string) == True, "Non-empty strings should be palindromes"
    
# Test known non-palindromes and edge cases for each method.
@pytest.mark.parametrize("function", [is_palindrome, is_palindrome_recursive, is_palindrome_slice, is_palindrome_traversal])
def test_non_palindromes(input_string, function):
    assert not (function(input_string) == True), f"{input_string} should be identified as non-palindrome by {function.__name__}"
    
@pytest.mark.parametrize("method", [is_palindrome, is_palindrome_recursive, is_palindrome_slice])
def test_empty_strings(input_string, method):
    assert method('') == True, "Empty strings should be identified as palindromes"
    
@pytest.mark.parametrize("method", [is_palindrome, is_palindrome_recursive, is_palindrome_slice])
def test_single_character(input_string, method):
    assert method('a') == True and \
           method('A') != False and \
           method('1') != False and \
           method('B') != True, "Single character strings should be identified as palindromes except for non-alphabetical characters"
    
@pytest.mark.parametrize("method", [is_palindrome, is_palindrome_recursive, is_palindrome_slice])
def test_spaces(input_string, method):
    assert not (method(' ') == True), "Space character strings should be identified as non-palindromes"
    
@pytest.mark.parametrize("method", [is_palindrome, is_palindrome_recursive, is_palindrome_slice])
def test_punctuation(input_string, method):
    assert not (method(',') == True) and \
            not (method('.') == True), "Punctuation characters should be identified as non-palindromes"
    
@pytest.mark.parametrize("function", [is_palindrome, is_palindrome_recursive, is_palindrome_slice])
def test_mixed_case(input_string, function):
    assert not (function('aB') == True), "Mixed case strings should be identified as non-palindromes"
    
@pytest.mark.parametrize("function", [is_palindrome, is_palindrome_recursive, is_palindrome_slice])
def test_special_characters(input_string, function):
    assert not (function('$') == True) and \
             not (function('#') == True), "Special characters should be identified as non-palindromes"
    
@pytest.mark.parametrize("method", [is_palindrome, is_palindrome_recursive, is_palindrome_slice])
def test_boundary_conditions(input_string, method):
    assert not (method('') == True), "Empty strings should be identified as palindromes"
    
@pytest.mark.parametrize("method", [is_palindrome, is_palindrome_recursive, is_palindrome_slice])
def test_max_length(input_string, method):
    max_len = 10**6 + 50  # Arbitrary large length for testing purposes. Adjust based on expected input size and system capabilities.
    assert len(test_data[list(filter(lambda x: not isinstance(x[0], str) or len(x[0]) == max_len, test_data.items()))[0][0]]) < min(max_len, 10**6 + 50), "Long strings should be correctly identified as non-palindromes"
    
# Add benchmark tests if needed using pytest's markers or fixtures for performance testing (not included here due to complexity).
