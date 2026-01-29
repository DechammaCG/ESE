import pytest

from src.boyer_moore_search import BoyerMooreSearch

def test_bad_character_heuristic():
    bms = BoyerMooreSearch("ABAABA", "AB")
    positions = bms.bad_character_heuristic()
    assert positions == [0, 2, 4]

def test_bad_character_heuristic_shift_left():
    bms = BoyerMooreSearch("ABCDABCD", "AB")
    positions = bms.bad_character_heuristic()
    assert positions == []

def test_bad_character_heuristic_shift_right():
    bms = BoyerMooreSearch("AABABAAB", "AB")
    positions = bms.bad_character_heuristic()
    assert positions == [0, 2]