import pytest
from dp_theory import edit_distance, longest_common_subsequence, tsp_bitmask


@pytest.mark.parametrize(
    "a, b, expected",
    [
        ("kitten", "sitting", 3),
        ("", "abc", 3),
        ("abc", "abc", 0),
        ("sunday", "saturday", 3),
    ],
)
def test_edit_distance(a, b, expected):
    assert edit_distance(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        ("ABCBDAB", "BDCAB", 4),
        ("", "x", 0),
        ("abc", "abc", 3),
        ("abc", "def", 0),
    ],
)
def test_longest_common_subsequence(a, b, expected):
    assert longest_common_subsequence(a, b) == expected


@pytest.mark.parametrize(
    "dist, expected",
    [
        ([[0]], 0),
        ([[0, 5], [5, 0]], 10),
        (
            [
                [0, 10, 15, 20],
                [10, 0, 35, 25],
                [15, 35, 0, 30],
                [20, 25, 30, 0],
            ],
            80,
        ),
    ],
)
def test_tsp_bitmask(dist, expected):
    assert tsp_bitmask(dist) == expected
