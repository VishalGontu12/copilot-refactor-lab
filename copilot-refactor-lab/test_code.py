import pytest

from main import bubble_sort


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([3, 1, 2], [1, 2, 3]),
        ([5, 5, 1, 5, 2], [1, 2, 5, 5, 5]),
        ([-3, 0, -1, 2], [-3, -1, 0, 2]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_does_not_modify_input():
    values = [4, 2, 9, 1]

    result = bubble_sort(values)

    assert values == [4, 2, 9, 1]
    assert result is not values
