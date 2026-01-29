
import pytest
from src.wildcard_pattern_matching import *

# Input strings for testing, replace 'aab' and 'c*a*b' with other test cases as needed.
input_strings = [("aab", "c*a*b"), ("mississippi", "*ss*"), ("aaaaaa", ".*")]
patterns = ["c*a*b", "*ss*", "..."]  # Note: Patterns here are simplified for testing purpose, include more complex patterns with '.' and '*'.

@pytest.mark.parametrize("input_string, pattern", [(is, pat) for istr in input_strings for pat in patterns])
def test_match_pattern(input_string, pattern):
    result = match_pattern(input_string, pattern)
    
    # Test cases where the string matches with various complexities of wildcard.
    if "*" not in pattern and len(set(re.split('[*]', input_string))) == 1:
        assert result is True
    else:
        for i, char in enumerate(input_string):
            # Test exact character matches except '.' cases where any match should be considered valid regardless of pattern position.
            if len(pattern) > (i + 1) and pattern[i] == input_string[i]:
                continue
            
            assert result is False, f"Expected True for a correct mapping but got {result} when comparing '{input_string}' with '{pattern}' at position {i}"
