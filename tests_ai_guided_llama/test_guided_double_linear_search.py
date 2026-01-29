from src.double_linear_search import *

def test_double_linear_search_item_found_line1():
    assert double_linear_search([1, 2, 3], 1) == 0

def test_double_linear_search_item_not_found_line4():
    assert double_linear_search([1, 2, 3], 4) == -1

def test_double_linear_search_item_found_line23():
    assert double_linear_search([1, 5, 5, 10], 5) == 1

def test_double_linear_search_item_not_found_line24():
    assert double_linear_search([1, 2, 3], 4) == -1

def test_double_linear_search_item_found_line25():
    assert double_linear_search([1, 5, 5, 10], 5) == 1

def test_double_linear_search_item_not_found_line26():
    assert double_linear_search([1, 2, 3], 4) == -1

def test_double_linear_search_item_found_line27():
    assert double_linear_search([1, 2, 3], 2) == 1

def test_double_linear_search_item_not_found_line28():
    assert double_linear_search([1, 2, 3], 5) == -1

def test_double_linear_search_item_found_line30():
    assert double_linear_search([1, 2, 10, 11], 2) == 1

def test_double_linear_search_item_not_found_line31():
    assert double_linear_search([1, 2, 3, 4], 5) == -1

def test_double_linear_search_item_found_line33():
    assert double_linear_search([1, 5, 10, 15], 5) == 1

def test_double_linear_search_item_not_found_line36():
    assert double_linear_search([100, 101, 102], 103) == -1

def test_double_linear_search_item_found_line37():
    assert double_linear_search([1, 2, 3, 4], 4) == 3