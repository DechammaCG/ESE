

import pytest

from src.reverse_words import reverse_words


def test_reverse_words():

    assert reverse_words("hello world") == "world hello"


@pytest.mark.parametrize("input_str", ["   ", ""])  # Edge case with leading/trailing spaces and empty string

def test_empty_or_mixed_spaces(input_str):

    assert reverse_words(input_str) == input_str  # Spaces should remain in the same order as they are reversed words.


@pytest.mark.parametrize("input_str", ["a b c"])

def test_single_word(input_str):

    assert reverse_words(input_str) == "c b a"  # Single word should be reversed with spaces around it unchanged, except for the order of characters.


@pytest.mark.parametrize("input_str", ["a ", "b c"])

def test_multiple_words(input_str):

    assert reverse_words(input_str) == input_str  # Words separated by only space should not be reversed, spaces remain in order.


@pytest.mark.parametrize("input_str", ["a\nb c"])

def test_multiple_words_with_different_separators(input_str):

    assert reverse_words(input_str) == "c b a"  # Words separated by different separators should be reversed.


@pytest.mark.parametrize("input_str", ["a,b, c"])

def test_multiple_words_with_commas(input_str):

    assert reverse_words(input_str) == "c, b, a"  # Commas should remain in place while words are reversed.


@pytest.mark.parametrize("input_str", ["a-b-c"])

def test_multiple_words_with_hyphens(input_str):

    assert reverse_words(input_str) == "c-b-a"  # Hyphens should remain in place while words are reversed.


@pytest.mark.parametrize("input_str", [""])

def test_empty_string(input_str):

    assert reverse_words(input_str) == ""  # Empty string case is tested for returning empty result without exception.

