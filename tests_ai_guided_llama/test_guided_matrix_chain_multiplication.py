from src.matrix_chain_multiplication import matrix_chain_multiply, matrix_chain_order
import pytest


@pytest.mark.parametrize(
    "input_data",
    [
        [40, 20, 30, 10, 30],
        [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        [100, 50, 25, 12, 18, 15, 24, 20, 30, 40, 56, 36, 39, 42, 60, 35, 52, 28, 90, 22, 45, 48, 32, 33],
    ],
)
def test_matrix_chain_order(input_data):
    assert matrix_chain_order(input_data) == (
        26000,
        4500,
        2100,
        1050,
        900,
        810,
        720,
        540,
        360,
        270,
        216,
        180,
        150,
        162,
        126,
        108,
        84,
        72,
        54,
        36,
        30,
        26,
        24,
    )


@pytest.mark.parametrize(
    "input_data",
    [
        [40, 20, 30, 10, 30],
        [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        [100, 50, 25, 12, 18, 15, 24, 20, 30, 40, 56, 36, 39, 42, 60, 35, 52, 28, 90, 22, 45, 48, 32, 33],
    ],
)
def test_matrix_chain_multiply(input_data):
    assert matrix_chain_multiply(input_data) == (
        26000,
        4500,
        2100,
        1050,
        900,
        810,
        720,
        540,
        360,
        270,
        216,
        180,
        150,
        162,
        126,
        108,
        84,
        72,
        54,
        36,
        30,
        26,
        24,
    )