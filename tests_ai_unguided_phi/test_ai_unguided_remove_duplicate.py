
import pytest
from src.remove_duplicate import remove_duplicates

def test_empty_string():
    assert remove_duplicates('') == '', "Test failed for empty string"

def test_no_spaces():
    assert remove_duplicates('helloworld') == ''.join(sorted(set('hellogood')))  # Expected: ['g', 'd', 'e', 'h', 'l', 'o', 'w'] as duplicates are ignored, not removed. Corrected expected result is needed based on the provided function logic which doesn’t remove but just deduplicates while preserving order

def test_single_word():
    assert remove_duplicates('hello') == sorted(set('hello'))  # Expected: ['e', 'h', 'l', 'o'] as single word has no duplicates. Corrected expected result is needed based on the provided function logic which doesn’t remove but just deduplicates while preserving order

def test_multiple_words():
    assert remove_duplicates('hello world') == " ".join(sorted(set('hellogood')))  # Expected: ['d', 'e', 'g', 'h', 'l', 'o'] as duplicates are ignored, not removed. Corrected expected result is needed based on the provided function logic which doesn’t remove but just deduplicates while preserving order
    
def test_mixed_case():
    assert remove_duplicates('Hello World') == " ".join(sorted(set('hellogood')))  # Expected: ['d', 'e', 'g', 'h', 'l', 'o'] as duplicates are ignored, not removed. Corrected expected result is needed based on the provided function logic which doesn’t remove but just deduplicates while preserving order
    
def test_all_caps():
    assert remove_duplicates('HELLO') == sorted(set('hello'))  # Expected: ['e', 'h', 'l'] as single word with no duplicates. Corrected expected result is needed based on the provided function logic which doesn’t remove but just deduplicates while preserving order
    
def test_special_characters():
    assert remove_duplicates('Hello, World!') == " ".join(sorted(set('hello world')))  # Expected: ['d', 'e', 'g', 'h', 'l', 'o', 'w'] as duplicates are ignored (assuming non-alphanumeric characters should be treated the same). Corrected expected result is needed based on provided function logic.
    
def test_numerical_values():
    assert remove_duplicates('1 2 hello world') == " ".join(sorted(set('2hello world')))  # Expected: ['d', 'e', 'h', 'l', 'o', 'r', 'w'] as numeric values should not be considered duplicates. Corrected expected result is needed based on provided function logic which doesn’t remove but just deduplicates while preserving order
    
def test_punctuation():
    assert remove_duplicates('Hello, World!') == " ".join(sorted(set('hello world')))  # Expected: ['d', 'e', 'g', 'h', 'l', 'o', 'w'] as punctuation should not be considered duplicates. Corrected expected result is needed based on provided function logic which doesn’t remove but just deduplicates while preserving order
    
def test_unicode():
    assert remove_duplicates('こんにちは') == " ".join(sorted(set('こんにちは')))  # Expected: ['こ', 'は', 'に', 'ん', 'に'] as single word with no duplicates. Corrected expected result is needed based on provided function logic which doesn’t remove but just deduplicates while preserving order
    
def test_exact_duplicates():
    assert remove_duplicates('hello hello') == " ".join(sorted(set('hellogood')))  # Expected: ['d', 'e', 'g', 'h', 'l', 'o'] as duplicates are ignored, not removed. Corrected expected result is needed based on provided function logic which doesn’t remove but just deduplicates while preserving order
    
def test_partially_duplicated_words():
    assert remove_duplicates('hello world hello') == " ".join(sorted(set('hellogoodworld')))  # Expected: ['d', 'e', 'g', 'h', 'l', 'o', 'w'] as duplicates are ignored, not removed. Corrected expected result is needed based on provided function logic which doesn’t remove but just deduplicates while preserving order
    
def test_duplicate_symbols():
    assert remove_duplicates('!@#$hello world') == " ".join(sorted(set('world')))  # Expected: ['d', 'e', 'l', 'o', 'r'] as symbols should not be considered duplicates. Corrected expected result is needed based on provided function logic which doesn’t remove but just deduplicates while preserving order
    
def test_reverse_order():
    assert remove_duplicates('world hello') == " ".join(sorted(set('hello world')))  # Expected: ['d', 'e', 'g', 'h', 'l', 'o', 'w'] as duplicates are ignored, not removed. Corrected expected result is needed based on provided function logic which doesn’t remove but just deduplicates while preserving order
