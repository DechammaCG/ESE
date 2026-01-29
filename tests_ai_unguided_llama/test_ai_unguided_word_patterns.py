import pytest
from src.word_patterns import *

def test_get_word_pattern_empty_string():
    assert get_word_pattern("") == ""

def test_get_word_pattern_single_letter():
    assert get_word_pattern("a") == "1"

def test_get_word_pattern_multiple_letters():
    assert get_word_pattern("abc") == "1.2"

def test_get_word_pattern_repeated_letter():
    assert get_word_pattern("aa") == "1.1"

def test_get_word_pattern_empty_file():
    word_list = []
    all_patterns = {}
    for word in word_list:
        pattern = get_word_pattern(word)
        if pattern in all_patterns:
            all_patterns[pattern].append(word)
        else:
            all_patterns[pattern] = [word]
    assert len(all_patterns) == 0

def test_get_word_pattern_large_file():
    with open("large_dictionary.txt", "w") as in_file:
        for i in range(10000):
            in_file.write(str(i) + "\n")
    word_list = []
    all_patterns = {}
    start_time = time.time()
    for line in open("large_dictionary.txt"):
        word_list.append(line.strip())
    for word in word_list:
        pattern = get_word_pattern(word)
        if pattern in all_patterns:
            all_patterns[pattern].append(word)
        else:
            all_patterns[pattern] = [word]
    total_time = round(time.time() - start_time, 2)
    assert len(all_patterns) > 0
    assert total_time < 10

def test_get_word_pattern_large_file_multiple_readings():
    with open("large_dictionary.txt", "w") as in_file:
        for i in range(10000):
            in_file.write(str(i) + "\n")
    word_list = []
    all_patterns = {}
    start_time1 = time.time()
    for line in open("large_dictionary.txt"):
        word_list.append(line.strip())
    for word in word_list:
        pattern = get_word_pattern(word)
        if pattern in all_patterns:
            all_patterns[pattern].append(word)
        else:
            all_patterns[pattern] = [word]
    total_time1 = round(time.time() - start_time1, 2)
    
    assert len(all_patterns) > 0

    with open("large_dictionary.txt", "w") as in_file:
        for i in range(10000):
            in_file.write(str(i) + "\n")
    word_list = []
    all_patterns = {}
    start_time2 = time.time()
    for line in open("large_dictionary.txt"):
        word_list.append(line.strip())
    for word in word_list:
        pattern = get_word_pattern(word)
        if pattern in all_patterns:
            all_patterns[pattern].append(word)
        else:
            all_patterns[pattern] = [word]
    total_time2 = round(time.time() - start_time2, 2)
    
    assert len(all_patterns) > 0
    assert total_time1 < total_time2

def test_get_word_pattern_empty_word_list():
    word_list = []
    all_patterns = {}
    for word in word_list:
        pattern = get_word_pattern(word)
        if pattern in all_patterns:
            all_patterns[pattern].append(word)
        else:
            all_patterns[pattern] = [word]
    assert len(all_patterns) == 0

def test_get_word_pattern_large_dictionary():
    with open("large_dictionary.txt", "w") as in_file:
        for i in range(10000):
            in_file.write(str(i) + "\n")
    word_list = []
    all_patterns = {}
    start_time = time.time()
    for line in open("large_dictionary.txt"):
        word_list.append(line.strip())
    for word in word_list:
        pattern = get_word_pattern(word)
        if pattern in all_patterns:
            all_patterns[pattern].append(word)
        else:
            all_patterns[pattern] = [word]
    total_time = round(time.time() - start_time, 2)
    assert len(all_patterns) > 0
    assert total_time < 10

def test_get_word_pattern_large_dictionary_multiple_readings():
    with open("large_dictionary.txt", "w") as in_file:
        for i in range(10000):
            in_file.write(str(i) + "\n")
    word_list = []
    all_patterns = {}
    start_time1 = time.time()
    for line in open("large_dictionary.txt"):
        word_list.append(line.strip())
    for word in word_list:
        pattern = get_word_pattern(word)
        if pattern in all_patterns:
            all_patterns[pattern].append(word)
        else:
            all_patterns[pattern] = [word]
    total_time1 = round(time.time() - start_time1, 2)
    
    assert len(all_patterns) > 0

    with open("large_dictionary.txt", "w") as in_file:
        for i in range(10000):
            in_file.write(str(i) + "\n")
    word_list = []
    all_patterns = {}
    start_time2 = time.time()
    for line in open("large_dictionary.txt"):
        word_list.append(line.strip())
    for word in word_list:
        pattern = get_word_pattern(word)
        if pattern in all_patterns:
            all_patterns[pattern].append(word)
        else:
            all_patterns[pattern] = [word]
    total_time2 = round(time.time() - start_time2, 2)
    
    assert len(all_patterns) > 0
    assert total_time1 < total_time2