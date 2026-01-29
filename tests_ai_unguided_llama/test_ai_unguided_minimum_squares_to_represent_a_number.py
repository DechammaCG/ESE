import math
import sys
from src.minimum_squares_to_represent_a_number import *

def test_minimum_squares_to_represent_a_number_empty_input():
    assert minimum_squares_to_represent_a_number(0) == 1

def test_minimum_squares_to_represent_a_number_edge_case_0():
    assert minimum_squares_to_represent_a_number(0) == 1

def test_minimum_squares_to_represent_a_number_edge_case_1():
    assert minimum_squares_to_represent_a_number(1) == 1

def test_minimum_squares_to_represent_a_number_edge_case_large_number():
    assert minimum_squares_to_represent_a_number(1000) > 20

def test_minimum_squares_to_represent_a_number_invalid_answer():
    answers = [-1] * (1000 + 1)
    answers[0] = 0
    for i in range(1, 1000 + 1):
        answer = sys.maxsize
        root = int(math.sqrt(i))
        for j in range(1, root + 1):
            current_answer = 1 + answers[i - (j**2)]
            answer = min(answer, current_answer)
        answers[i] = answer
    assert minimum_squares_to_represent_a_number(1000) == answers[1000]

