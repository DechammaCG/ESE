from src.double_sort import *
import pytest

def test_1():
    input_list = [-7, -6, -5, -4, -3, -2, -1]
    assert double_sort(input_list) == [-7, -6, -5, -4, -3, -2, -1]

def test_4():
    input_list = []
    assert double_sort(input_list) == []

def test_20():
    input_list = [10, 16, 29, -42]
    assert sorted(double_sort(input_list)) == sorted([10, 16, 29, -42])

def test_21():
    input_list = [-6, -5, -4, -3, -2, -1]
    assert double_sort(input_list) == [-6, -5, -4, -3, -2, -1]

def test_24():
    input_list = [10, 16, 29, -42, -7]
    assert sorted(double_sort(input_list)) == sorted([10, 16, 29, -42, -7])

def test_26():
    input_list = [-6, -5, -4, -3, -2, -1, -7]
    assert double_sort(input_list) == [-7, -6, -5, -4, -3, -2, -1]

def test_27():
    input_list = [10, 16, 29, -42, -6]
    assert sorted(double_sort(input_list)) == sorted([10, 16, 29, -42, -6])

def test_29():
    input_list = [-7, -6, -5, -4, -3, -2, -1, -8]
    assert double_sort(input_list) == [-8, -7, -6, -5, -4, -3, -2, -1]

def test_30():
    input_list = [10, 16, 29, -42, -9]
    assert sorted(double_sort(input_list)) == sorted([10, 16, 29, -42, -9])

def test_37():
    input_list = [-8, -7, -6, -5, -4, -3, -2, -1, -10]
    assert double_sort(input_list) == [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1]

def test_40():
    input_list = [11, 17, 31, -43, -11]
    assert sorted(double_sort(input_list)) == sorted([11, 17, 31, -43, -11])

def test_42():
    input_list = [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1, -12]
    assert double_sort(input_list) == [-12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1]

def test_43():
    input_list = [12, 18, 32, -44, -12]
    assert sorted(double_sort(input_list)) == sorted([12, 18, 32, -44, -12])

def test_44():
    input_list = [-11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, -13]
    assert double_sort(input_list) == [-13, -12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1]