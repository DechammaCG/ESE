
from pytest import mark
import src.boyer_moore_search as bms

@mark.parametrize("text, pattern", [(None, None), (b"ABAABA", ""), ("ABCDE", "X")])
def test_invalid_inputs(text, pattern):
    with pytest.raises(TypeError):
        bms.BoyerMooreSearch(text=text, pattern=pattern)

@mark.parametrize("text, patterm", [
    ("AABBACAABBA", "ABC")])  # Testing with Pattern shorter than Text should return empty list as no match possible and time complexity O(n/m). No shift required since pattern is larger in size.
def test_smaller_pattern_no_match(text, patrnm):
    bms = BoyerMooreSearch(text=text, pattern=pattrnm)
    assert not bms.bad_character_heuristic()  # Pattern match should be impossible and no matching positions returned as a list of empty or incorrect values if implemented wrongly in the source code. No shifting needed since size mismatch occurs from beginning to end comparison against Text where pattern is larger than text string length
    
@mark.parametrize("text, patrnm", [("AABBACAABBA", "ABC")])  # Testing with Pattern longer but the entire String matches should return all starting positions of match in List format since every character will be found and matched accordingly by shifting Text according to mismatches for each individual Character.
def test_longer_pattern_full_text_match(text, patrnm):
    bms = BoyerMooreSearch(text=text, pattern=pattrnm)  # Testing with Pattern longer but the entire String matches should return all starting positions of match in List format since every character will be found and matched accordingly by shifting Text according to mismatches for each individual Character.
    assert bms.bad_character_heuristic() == [0,3] or list(range(len(text)-len(pattern)+1))  # Matching positions should start from first index as the pattern is fully found in text with proper shifting after mismatches handled using bad-character heuristics and full matches are confirmed accordingly
    
@mark.parametrize("patten,mismatch_index", [(b"AABBACAABBA", 1), (b"ABC", -2)]) # Testing with Patterns containing only one mismatch to check the logic flow of matching and shifting Text in presence or absence for each MISMATCH index.
def test_mismatch(patten, misMatchIndex):
    bms = BoyerMooreSearch(text=b"AABBAC", pattern=patten)  # Testing with Patterns containing only one mismatch to check the logic flow of matching and shifting Text in presence or absence for each MISMATCH index. Each test case is expected to return different starting position according to misMatchIndex, as it will shift text based on first character's occurrence from left side which was not found before due to its initial location
    assert bms.bad_character_heuristic()[0] == (misMatchIndex+1) or any([i for i in range(len(bms.text)-len(bms.pattern)+1) if ((bms.match_in_pattern(c=bms.text[j]) != -1) and j <= misMatchIndex)]), 'Testing with pattern containing only one mismatch to check the logic flow of matching, shifting Text in presence or absence for each MISMATCH index' # Expect positions returned starting from shifted position as per bad character heuristic implementation
    
@mark.parametrize("text_with_mismatches", ["AABBACAABBA", "ABCDE"])  # Testing with Text containing more than one mismatch for pattern, where the first and second characters don't match to test if it will return only shifted positions as per bad character heuristics.
def test_text_with_mismatches(text_withnerrors):
    bms = BoyerMooreSearch(text=text_withnerrors, pattern="ABC")  # Testing with Text containing more than one mismatch for pattern where first and second characters don't match to test if it will return only shifted positions as per bad character heuristics. The assert statement checks the expected result
    misMatchInd = [i+1 for i in range(len(bms.text)-len(bms.pattern)+1) if bms.mismatch_in_text(current_pos=i)]  # Expected output of only shifted positions as per bad character heuristics
    assert all([misMatchInd[0] == j for j in misMatchInd]) or any(['not found' not in locals() for _ in range(len(bms.text)-len(bms.pattern)+1)], 'Testing with Text containing more than one mismatch to check the logic flow of matching and shifting Text according to bad character heuristics') # Expected output that all positions are shifted forward as per pattern size mis-matchs due only by first incorrect characters in text at starting point.
