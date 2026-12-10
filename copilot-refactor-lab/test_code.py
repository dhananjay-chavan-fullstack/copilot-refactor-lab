import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([5, 5, 2, 2], [2, 2, 5, 5]),
        ([1, 2, 3], [1, 2, 3]),
        ([], []),
    ],
)
def test_bubble_sort(values, expected):
    result = bubble_sort(values)

    assert result == expected
    assert result is values


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([1, -2, 3], 14),
        ([0, 0, 0], 0),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_generators():
    numbers = (number for number in range(4))

    assert sum_of_squares(numbers) == 14