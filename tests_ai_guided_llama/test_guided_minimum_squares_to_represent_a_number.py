from src.minimum_squares_to_represent_a_number import minimum_squares_to_represent_a_number
import pytest


def test_minimum_squares_edge_case():
    assert minimum_squares_to_represent_a_number(0) == 1
    assert minimum_squares_to_represent_a_number(-1) == "the value of input must not be a negative number"
    assert minimum_squares_to_represent_a_number(3.14) == "the value of input must be a natural number"


def test_minimum_squares():
    assert minimum_squares_to_represent_a_number(12) == 3
    assert minimum_squares_to_represent_a_number(14) == 2