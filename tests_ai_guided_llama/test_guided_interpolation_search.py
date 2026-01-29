from src.interpolation_search import *

def test_line_18():
    sorted_collection = [1, 2, 4, 6, 8, 9]
    item = 6
    assert interpolation_search(sorted_collection, item) == 3
    
def test_line_19():
    sorted_collection = [1, 2, 4, 6, 8, 9]
    item = 5
    assert interpolation_search(sorted_collection, item) is None
    
def test_line_20():
    sorted_collection = [1, 2, 4, 6, 8, 9]
    item = 7
    assert interpolation_search(sorted_collection, item) is None

def test_line_28():
    sorted_collection = [10, 11, 15, 17, 20, 21]
    item = 16
    assert interpolation_search(sorted_collection, item) == 4
    
def test_line_33():
    sorted_collection = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 6
    assert interpolation_search(sorted_collection, item) == 5

def test_line_34():
    sorted_collection = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 7
    assert interpolation_search(sorted_collection, item) == 6

def test_line_35():
    sorted_collection = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10
    assert interpolation_search(sorted_collection, item) is None
    
def test_line_36():
    sorted_collection = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 9
    assert interpolation_search(sorted_collection, item) == 8

def test_line_37():
    sorted_collection = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 10
    assert interpolation_search(sorted_collection, item) is None
    
def test_line_38():
    sorted_collection = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 8
    assert interpolation_search(sorted_collection, item) == 4

def test_line_39():
    sorted_collection = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 0
    assert interpolation_search(sorted_collection, item) is None
    
def test_line_40():
    sorted_collection = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 1
    assert interpolation_search(sorted_collection, item) == 0

def test_line_42():
    sorted_collection = [10, 11, 15, 17, 20, 21, 22, 23, 24, 25]
    item = 18
    assert interpolation_search(sorted_collection, item) == 7
    
def test_line_43():
    sorted_collection = [10, 11, 15, 17, 20, 21, 22, 23, 24, 25]
    item = 19
    assert interpolation_search(sorted_collection, item) is None

def test_line_56():
    sorted_collection = [50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180]
    item = 125
    assert interpolation_search(sorted_collection, item) == 12
    
def test_line_57():
    sorted_collection = [50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180]
    item = 126
    assert interpolation_search(sorted_collection, item) is None

def test_line_58():
    sorted_collection = [50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180]
    item = 164
    assert interpolation_search(sorted_collection, item) is None

def test_line_71():
    sorted_collection = [10, 11, 15, 17, 20, 21, 22, 23, 24, 25, 150, 160, 170, 180]
    item = 130
    assert interpolation_search(sorted_collection, item) == 12

def test_line_72():
    sorted_collection = [10, 11, 15, 17, 20, 21, 22, 23, 24, 25, 150, 160, 170, 180]
    item = 126
    assert interpolation_search(sorted_collection, item) is None

def test_line_73():
    sorted_collection = [10, 11, 15, 17, 20, 21, 22, 23, 24, 25, 150, 160, 170, 180]
    item = 120
    assert interpolation_search(sorted_collection, item) == 11

def test_line_74():
    sorted_collection = [10, 11, 15, 17, 20, 21, 22, 23, 24, 25, 150, 160, 170, 180]
    item = 145
    assert interpolation_search(sorted_collection, item) is None

def test_line_75():
    sorted_collection = [10, 11, 15, 17, 20, 21, 22, 23, 24, 25, 150, 160, 170, 180]
    item = 135
    assert interpolation_search(sorted_collection, item) == 12

def test_line_78():
    sorted_collection = [10, 11, 15, 17, 20, 21, 22, 23, 24, 25, 150, 160, 170, 180]
    item = 190
    assert interpolation_search(sorted_collection, item) is None