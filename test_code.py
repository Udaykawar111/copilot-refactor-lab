import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 4, 2], [1, 2, 3, 4]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([2, 2, 1, 2], [1, 2, 2, 2]),
        ([7], [7]),
        ([], []),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_sorts_in_place():
    values = [4, 3, 2, 1]

    result = bubble_sort(values)

    assert result is values
    assert values == [1, 2, 3, 4]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([2, 2], 8),
        ([-1, -2, 3], 14),
        ((0, 4), 16),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_an_iterable():
    assert sum_of_squares(number for number in range(4)) == 14