from src.longest_common_subsequence import *

def test_lcs_data_44():
    a = "ABC"
    b = "ABCD"
    ln, subseq = longest_common_subsequence(a, b)
    assert ln == 2
    assert subseq == "AB"

def test_lcs_data_52():
    a = "xyz"
    b = "xyy"
    ln, subseq = longest_common_subsequence(a, b)
    assert ln == 3
    assert subseq == "xy"

def test_lcs_data_53():
    a = "abcd"
    b = "abcde"
    ln, subseq = longest_common_subsequence(a, b)
    assert ln == 2
    assert subseq == "ab"

def test_lcs_data_54():
    a = "abcd"
    b = "cdab"
    ln, subseq = longest_common_subsequence(a, b)
    assert ln == 3
    assert subseq == "abdc"

def test_lcs_data_55():
    a = "abcde"
    b = "ace"
    ln, subseq = longest_common_subsequence(a, b)
    assert ln == 2
    assert subseq == "ac"

def test_lcs_data_57():
    a = "abcdefgh"
    b = "defghij"
    ln, subseq = longest_common_subsequence(a, b)
    assert ln == 0
    assert subseq == ""

def test_lcs_data_58():
    a = ""
    b = ""
    ln, subseq = longest_common_subsequence(a, b)
    assert ln == 0
    assert subseq == ""