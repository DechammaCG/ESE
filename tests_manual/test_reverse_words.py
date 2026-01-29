import pytest
from src.reverse_words import reverse_words

def test_reverse_words_standard():
    assert reverse_words("I love Python") == 'Python love I'

def test_reverse_words_multiple_spaces():
    assert reverse_words("I     Love          Python") == 'Python Love I'