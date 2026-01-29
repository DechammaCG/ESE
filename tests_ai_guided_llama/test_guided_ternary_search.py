from src.ternary_search import *

import pytest

def test_ite_ternary_search():
    collection = [10, 14, 20, 25, 26, 27, 28, 31, 36, 37, 38, 39, 40, 42, 43, 45, 46, 47, 48, 50, 51, 52, 53, 56, 57, 58, 61, 66, 67, 68, 69, 70, 72, 73, 74, 75, 77, 78, 79, 80, 82, 84, 87, 90, 91, 92, 93, 94, 95, 96, 97, 98, 100]
    target = 10
    assert ite_ternary_search(collection, target) == 0

def test_rec_ternary_search():
    collection = [10, 14, 20, 25, 26, 27, 28, 31, 36, 37, 38, 39, 40, 42, 43, 45, 46, 47, 48, 50, 51, 52, 53, 56, 57, 58, 61, 66, 67, 68, 69, 70, 72, 73, 74, 75, 77, 78, 79, 80, 82, 84, 87, 90, 91, 92, 93, 94, 95, 96, 97, 98, 100]
    target = 10
    assert rec_ternary_search(0, len(collection) - 1, collection, target) == 0

def test_precision():
    collection = [10, 14, 20, 25, 26, 27, 28, 31, 36, 37, 38, 39, 40, 42, 43, 45, 46, 47, 48, 50, 51, 52, 53, 56, 57, 58, 61, 66, 67, 68, 69, 70, 72, 73, 74, 75, 77, 78, 79, 80, 82, 84, 87, 90, 91, 92, 93, 94, 95, 96, 97, 98, 100]
    target = 10
    assert ite_ternary_search(collection, target) == 0

def test_input():
    collection = [10, 14, 20, 25, 26, 27, 28, 31, 36, 37, 38, 39, 40, 42, 43, 45, 46, 47, 48, 50, 51, 52, 53, 56, 57, 58, 61, 66, 67, 68, 69, 70, 72, 73, 74, 75, 77, 78, 79, 80, 82, 84, 87, 90, 91, 92, 93, 94, 95, 96, 97, 98, 100]
    target = 10
    assert rec_ternary_search(0, len(collection) - 1, collection, target) == 0