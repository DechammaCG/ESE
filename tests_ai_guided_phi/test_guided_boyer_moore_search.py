import pytest
from src.boyer_moore_search import BoyerMooreSearch

@pytest.fixture
def bms_instance():
    return BoyerMooreSearch(text="ABAABA", pattern="AB")

def test_match_in_pattern(bms_instance):
    assert bms_instance.match_in_pattern("B") == 1

def test_mismatch_in_text(bms_instance):
    assert bms_instance.mismatch_in_text(2) == 3

def test_bad_character_heuristic(bms_instance):
    assert bms_instance.bad_character_heuristic() == [0, 3]