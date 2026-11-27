import asyncio

import pytest

import sys, matrix_spiral
print("MATRIX_SPIRAL:", matrix_spiral, getattr(matrix_spiral, "__file__", None))
print("PATH:", sys.path)

from matrix_spiral import get_matrix
from matrix_spiral.spiral import spiral_counterclockwise

SOURCE_URL = (
    "https://raw.githubusercontent.com/avito-tech/"
    "python-trainee-assignment/main/matrix.txt"
)
TRAVERSAL = [
    10, 50, 90, 130,
    140, 150, 160, 120,
    80, 40, 30, 20,
    60, 100, 110, 70,
]


def test_get_matrix():
    assert asyncio.run(get_matrix(SOURCE_URL)) == TRAVERSAL


@pytest.mark.parametrize(
    "matrix, expected",
    [
        ([[1]], [1]),
        ([[1, 2], [3, 4]], [1, 3, 4, 2]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 4, 7, 8, 9, 6, 3, 2, 5]),
        (
            [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]],
            [1, 5, 9, 13, 14, 15, 16, 12, 8, 4, 3, 2, 6, 10, 11, 7],
        ),
    ],
)
def test_spiral(matrix, expected):
    assert spiral_counterclockwise(matrix) == expected