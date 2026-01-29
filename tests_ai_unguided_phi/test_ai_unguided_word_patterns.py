
import pytest
from src.word_patterns import get_word_pattern

def test_get_word_pattern():
    assert get_word_pattern("") == "."
    
def test_get_word_pattern_single_character():
    word = "a"
    expected = "0"  # Assuming a unique pattern for single characters
    result = get_word_pattern(word)
    assert result == expected, f"Expected {expected}, but got {result}"
    
def test_get_word_pattern_repeating_characters():
    word = "aaaabbcddddee"
    pattern = ["0", "1", "2", ".", "3", "4"]  # Assuming a unique sequence for this specific case
    result = get_word_pattern(word)
    assert result == ".".join(pattern), f"Expected {'.'.join(pattern)}, but got {result}"
    
def test_get_word_pattern_mixed_case():
    word1 = "aAbbCddDDeEe"  # Assuming case insensitivity is handled within the function
    pattern1 = get_word_pattern(word1)
    assert len(set(pattern1)) == 5, f"Expected unique patterns for different characters, but got {len(set(pattern1))}"
    
def test_get_word_pattern_empty_file():
    with open("dictionary.txt", "w") as in_file:
        pass
        
    assert get_word_pattern("word"), pytest.raises(FileNotFoundError)  # Assuming file not found raises FileNotFoundError
    
def test_get_word_pattern_large_text():
    with open("dictionary.txt", "a") as in_file:
        for _ in range(100):
            in_file.write(f"{random.choice('abcdefghijklmnopqrstuvwxyz')}\n")  # Append random words to dictionary file
    
    start_time = time.time()
    get_word_pattern("a word from the large text list")  # Assuming this function can handle long texts efficiently
    total_time = round(time.time() - start01], 2)
    
    assert "Done!" in print("Done! ", len(all_patterns), f" pattern found in {total_time} seconds."), pytest.raises(Exception)  # Assuming this assertion raises an Exception if not done correctly within the given time limit
