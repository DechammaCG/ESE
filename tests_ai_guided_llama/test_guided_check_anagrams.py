from src.check_anagrams import check_anagrams
import pytest


def test_check_anagrams_valid_input():
    assert check_anagrams("Listen", "Silent") == True


def test_check_anagrams_no_common_letters():
    assert check_anagrams("Hello", "World") == False


@pytest.mark.parametrize("input_a, input_b, expected",
                         [("Anagram", "Nagaram", True), ("Not Anagram", "Not Nagaram", False),
                          ("same", "Same", False)])
def test_check_anagrams_valid_input_parametrize(input_a, input_b, expected):
    assert check_anagrams(input_a, input_b) == expected


def test_check_anagrams_empty_strings():
    assert check_anagrams("", "") == True
    assert check_anagrams("a", "") == False


@pytest.mark.parametrize("input_a, input_b",
                         [("abcde", "abced"), ("abcdE", "ABCDe"), (None, None)])
def test_check_anagrams_string_length(input_a, input_b):
    with pytest.raises(TypeError):
        check_anagrams(input_a, input_b)


def test_check_anagrams_default_value():
    assert check_anagrams("", "") == True


def test_check_anagrams_case_sensitivity():
    assert check_anagrams("Listen", "Silent") == False
    assert check_anagrams("LISTEN", "sIlEnT") == False