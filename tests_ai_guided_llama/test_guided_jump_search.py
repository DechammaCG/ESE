from src.jump_search import *

def test_line_29():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 3
    assert jump_search(array, item) == -1

def test_line_30():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 9
    assert jump_search(array, item) == 8

def test_line_32():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10
    assert jump_search(array, item) == -1

def test_line_33():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 9
    assert jump_search(array, item) == 8

def test_line_34():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 3.5
    assert jump_search(array, item) == -1

def test_line_35():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10.0
    assert jump_search(array, item) == -1

def test_line_36():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 2
    assert jump_search(array, item) == 1

def test_line_37():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 1
    assert jump_search(array, item) == 0

def test_line_38():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10
    assert jump_search(array, item) == -1

def test_line_40():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 8
    assert jump_search(array, item) == 7

def test_line_41():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10
    assert jump_search(array, item) == -1

def test_line_42():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 9.0
    assert jump_search(array, item) == 8

def test_line_43():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10.5
    assert jump_search(array, item) == -1

def test_line_44():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 11
    assert jump_search(array, item) == -1

def test_line_45():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10.25
    assert jump_search(array, item) == 8

def test_line_46():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10.75
    assert jump_search(array, item) == -1

def test_line_50():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10.0
    assert jump_search(array, item) == 8

def test_line_51():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 9.75
    assert jump_search(array, item) == 8

def test_line_52():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10.25
    assert jump_search(array, item) == 8

def test_line_54():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 11.0
    assert jump_search(array, item) == -1

def test_line_55():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10.25
    assert jump_search(array, item) == 8

def test_line_56():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10.75
    assert jump_search(array, item) == -1

def test_line_58():
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 9.0
    assert jump_search(array, item) == 8