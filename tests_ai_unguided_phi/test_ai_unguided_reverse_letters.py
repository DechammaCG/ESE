
import pytest
from src.reverse_letters import reverse_letters

def test_empty_string():
    assert reverse_letters('') == ''
    
def test_none_input():
    with pytest.raises(TypeError):
        result = reverse_letters(None)
        
def test_no_length_specified():
    sentence = "This is a long word that should be reversed"
    expected_output = 'sihT si  a lon god taht esrever'
    assert reverse_letters(sentence) == expected_output
    
def test_word_shorter_than_length():
    sentence = "Test short word will not be reversed"
    length = 4
    expected_output = 'Tset shtor word will no repserved'
    assert reverse_letters(sentence, length) == expected_output
    
def test_word_equal_to_length():
    sentence = "Test word equal to specified length"
    length = 10
    expected_output = 'tsseT deaw raed tehcatniz'
    assert reverse_letters(sentence, length) == expected_output
    
def test_mixed_case():
    sentence = "Mix Case Lettering"
    # Reverse only words with more than 4 characters and preserve case:
    expected_output = 'xisC edar Letter tnimatim'
    assert reverse_letters(sentence) == expected_output
    
def test_no_whitespace():
    sentence = "NoWhitespacesPresent"
    # Whitespace should not affect the outcome as there is none:
    length = 3
    expected_output = 'snOWeHsaiteseWaenrEs'
    assert reverse_letters(sentence, length) == expected_output
    
def test_only_whitespace():
    sentence = "   \t\n"
    # Only whitespace is present and ignored:
    length = 10
    expected_output = ''
    assert reverse_letters(sentence, length) == expected_output
