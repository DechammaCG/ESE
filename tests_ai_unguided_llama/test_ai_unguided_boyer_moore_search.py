from src.boyer_moore_search import *

class TestBoyerMooreSearch:
    def test_init(self):
        bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
        self.assertEqual(bms.text, "ABAABA")
        self.assertEqual(bms.pattern, "AB")

    def test_match_in_pattern(self):
        bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
        self.assertEqual(bms.match_in_pattern('B'), 1)
        self.assertEqual(bms.match_in_pattern('A'), -1)

    def test_mismatch_in_text(self):
        bms = BoyerMooreSearch(text="ABAABA", pattern="AB")
        self.assertEqual(bms.mismatch_in_text(0), 1)

    def test_bad_character_heuristic_no_match(self):
        bms = BoyerMooreSearch(text="ABCABC", pattern="ABCD")
        expected_result = [i for i in range(1, 6)]
        self.assertEqual(bms.bad_character_heuristic(), expected_result)

    def test_bad_character_heuristic_shifted_pattern(self):
        bms = BoyerMooreSearch(text="ABAABA", pattern="BCA")
        expected_result = []
        self.assertEqual(bms.bad_character_heuristic(), expected_result)

    def test_text_length_zero(self):
        with pytest.raises(ZeroDivisionError):
            BoyerMooreSearch(text="", pattern="AB")

    def test_pattern_length_zero(self):
        with pytest.raises(ZeroDivisionError):
            BoyerMooreSearch(text="ABC", pattern="")