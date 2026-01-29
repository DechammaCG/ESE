from src.wildcard_matching import *

def test_19():
    assert is_match('a', 'b*') == False

def test_23():
    assert is_match('aa', 'a*') == True

def test_24():
    assert is_match('ab', '?*') == False

def test_26():
    assert is_match('aab', '*') == True

def test_27():
    assert is_match('aaa', '*?') == True

def test_28():
    assert is_match('aa', '?a') == True

def test_30():
    assert is_match('a', '?*') == False

def test_31():
    assert is_match('ab', '*b') == False

def test_32():
    assert is_match('aaa', '??') == False

def test_33():
    assert is_match('', 'a*b') == True

def test_34():
    assert is_match('a', '?*') == False

def test_35():
    assert is_match('a', '*a') == True

def test_36():
    assert is_match('', '*?') == False

def test_39():
    assert is_match('aa', '??') == False

def test_41():
    assert is_match('aaa', '?a*') == True