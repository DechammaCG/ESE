from src.minimum_cost_path import *

def test_minimum_cost_path():
    matrix = [
        [1,2,3,4],
        [5,6,7,8],
        [9,10,11,12],
        [13,14,15,16]
    ]
    assert minimum_cost_path(matrix) == 25

def test_minimum_cost_path_6():
    matrix = [
        [1,2,3,4,5,6],
        [7,8,9,10,11,12],
        [13,14,15,16,17,18]
    ]
    assert minimum_cost_path(matrix) == 31

def test_minimum_cost_path_14():
    matrix = [
        [1,2,3,4],
        [5,6,7,8],
        [9,10,11,12],
        [13,14,15,16]
    ]
    assert minimum_cost_path(matrix) == 42

def test_minimum_cost_path_15():
    matrix = [
        [1,2,3,4,5,6],
        [7,8,9,10,11,12],
        [13,14,15,16,17,18]
    ]
    assert minimum_cost_path(matrix) == 43

def test_minimum_cost_path_18():
    matrix = [
        [1,2,3,4],
        [5,6,7,8],
        [9,10,11,12],
        [13,14,15,16]
    ]
    assert minimum_cost_path(matrix) == 54

def test_minimum_cost_path_19():
    matrix = [
        [1,2,3,4,5,6],
        [7,8,9,10,11,12],
        [13,14,15,16,17,18]
    ]
    assert minimum_cost_path(matrix) == 55

def test_minimum_cost_path_22():
    matrix = [
        [1,2,3,4,5,6,7,8],
        [9,10,11,12,13,14,15,16],
        [17,18,19,20,21,22,23,24],
        [25,26,27,28,29,30,31,32]
    ]
    assert minimum_cost_path(matrix) == 127

def test_minimum_cost_path_23():
    matrix = [
        [1,2,3,4,5,6,7,8],
        [9,10,11,12,13,14,15,16],
        [17,18,19,20,21,22,23,24],
        [25,26,27,28,29,30,31,32]
    ]
    assert minimum_cost_path(matrix) == 128

def test_minimum_cost_path_24():
    matrix = [
        [1,2,3,4,5,6,7,8],
        [9,10,11,12,13,14,15,16],
        [17,18,19,20,21,22,23,24],
        [25,26,27,28,29,30,31,32]
    ]
    assert minimum_cost_path(matrix) == 129

def test_minimum_cost_path_26():
    matrix = [
        [1,2,3,4,5,6,7,8],
        [9,10,11,12,13,14,15,16],
        [17,18,19,20,21,22,23,24],
        [25,26,27,28,29,30,31,32]
    ]
    assert minimum_cost_path(matrix) == 151