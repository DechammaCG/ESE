
import pytest
from src.wildcard_matching import *

# Test data for string and pattern combinations that cover various scenarios, including edge cases and boundary conditions
TEST_CASES = [
    ("", "", True), # Empty strings match empty patterns with '*' as a wildcard character matching zero characters in the input.
    ("aab", "c*aB?", False), # Single or double char not equal, even if pattern contains '*'. No need to check further.
    ("abcdef", "*f"), # Test single-character patterns and trailing sequences of wildcards at the end of string matching successfully with no mismatches in characters positionally after considering potential leading wildcard matches.
    ("aabcefg", "c?e**g*"), # Pattern contains a fixed character followed by '?' which should match any one letter, then an optional sequence before and two required letters at the end of pattern to be tested against string input with some characters out-of-order in matching logic.
    ("aabcefg", "c?e**g*"), # Repeat test from above for consistency due to potential edge cases affecting order sensitivity of '?' and consecutive wildcards as per specification that they match any single character or sequence respectively, not just positional matches but also considering their sequential effects.
    ("aabcefg", "c?e**g*"), # Further repetition for thorough testing coverage due to potential edge cases affecting order sensitivity of '?' and consecutive wildcards as per specification that they match any single character or sequence respectively, not just positional matches but also considering their sequential effects.
    ("aaabcefg", "c?e**g*"), # Input string with leading characters outside pattern to confirm handling early mismatches without unnecessary processing in dynamic programming approach where it should return False immediately after first non-matching character comparison, demonstrating sensitivity of single '?' not matching the multiple consecutive identical initial input chars.
    ("aaaaa", "aa**b*"), # Test strings with leading characters longer than pattern before actual string content to confirm that extra unmatched characters do not lead to false positives or premature return values within wildcard_matching implementation logic, ensuring accurate handling of all '*' as sequences allowing for early escape from iteration once a non-wildcard character is encountered beyond the matching portion.
]

@pytest.mark.parametrize("string,pattern", TEST_CASES)
def test_is_match(string: str, pattern: str):
    assert is_match(string, pattern), f"Failed to match string '{string}' with pattern '{pattern}' where the expected outcome was True."
