import pytest
from divide_conquer import closest_pair_distance, count_inversions, deterministic_select

# ---------- count_inversions ----------


@pytest.mark.parametrize(
    "arr, expected",
    [
        ([], 0),
        ([1, 2, 3], 0),
        ([3, 2, 1], 3),
        ([2, 4, 1, 3, 5], 3),
    ],
)
def test_count_inversions(arr, expected):
    assert count_inversions(arr) == expected


# ---------- closest_pair_distance ----------


def test_closest_pair_simple():
    assert closest_pair_distance([(0, 0), (3, 4)]) == 5.0


def test_closest_pair_diagonal():
    d = closest_pair_distance([(0, 0), (1, 1), (2, 2)])
    assert abs(d - 2**0.5) < 1e-9


def _brute_force_closest(points):
    best = float("inf")
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            dx = points[i][0] - points[j][0]
            dy = points[i][1] - points[j][1]
            best = min(best, (dx * dx + dy * dy) ** 0.5)
    return best


def test_closest_pair_vs_brute_force():
    points = [(2.0, 3.0), (12.0, 30.0), (40.0, 50.0), (5.0, 1.0), (12.0, 10.0)]
    expected = _brute_force_closest(points)
    assert abs(closest_pair_distance(points) - expected) < 1e-9


# ---------- deterministic_select ----------


def test_deterministic_select_basic():
    assert deterministic_select([3, 1, 2], 0) == 1
    assert deterministic_select([3, 1, 2], 2) == 3


@pytest.mark.parametrize(
    "arr",
    [
        [5, 3, 8, 1, 9, 2, 7],
        [10, 4, 4, 2, 8, 6, 1, 3],
        [1],
        [42, 17, 99, 0, 23, 11, 56, 78, 34],
    ],
)
def test_deterministic_select_vs_sorted(arr):
    for k in range(len(arr)):
        assert deterministic_select(arr[:], k) == sorted(arr)[k]
