import random

import pytest
from randomized import quickselect, randomized_quicksort, reservoir_sample


@pytest.mark.parametrize(
    "arr",
    [
        [],
        [1],
        [3, 1, 2],
        [5, 4, 3, 2, 1],
        [2, 2, 2, 2],
        [4, 1, 4, 1, 3, 3, 2],
        [-3, 0, -1, 7, 7, -3],
    ],
)
def test_randomized_quicksort_matches_sorted(arr):
    assert randomized_quicksort(arr) == sorted(arr)


def test_randomized_quicksort_does_not_mutate_input():
    arr = [5, 3, 8, 1, 9, 2]
    original = arr[:]
    result = randomized_quicksort(arr)
    assert arr == original  # the input is not modified
    assert result is not arr  # a new list is returned
    assert result == sorted(original)


def test_randomized_quicksort_is_deterministic_result():
    arr = [9, 1, 8, 2, 7, 3, 6, 4, 5]
    # Even with a random pivot, the result is always deterministic.
    for _ in range(20):
        assert randomized_quicksort(arr) == sorted(arr)


@pytest.mark.parametrize(
    "arr",
    [
        [3, 1, 2],
        [5, 4, 3, 2, 1],
        [4, 1, 4, 1, 3, 3, 2],
        [-3, 0, -1, 7, 7, -3],
        [42],
    ],
)
def test_quickselect_matches_sorted_index(arr):
    expected = sorted(arr)
    for k in range(len(arr)):
        assert quickselect(arr, k) == expected[k]


def test_quickselect_deterministic_result():
    arr = [9, 1, 8, 2, 7, 3, 6, 4, 5]
    expected = sorted(arr)
    for k in range(len(arr)):
        for _ in range(10):
            assert quickselect(arr, k) == expected[k]


def test_reservoir_sample_length_and_subset():
    stream = list(range(100))
    k = 10
    rng = random.Random(0)
    for _ in range(50):
        result = reservoir_sample(stream, k, rng)
        assert len(result) == k
        assert set(result) <= set(stream)
        assert len(set(result)) == k  # no repeated elements


def test_reservoir_sample_k_geq_len_returns_all():
    stream = [5, 3, 8, 1]
    rng = random.Random(0)
    # k equals the length
    assert sorted(reservoir_sample(stream, len(stream), rng)) == sorted(stream)
    # k larger than the length
    assert sorted(reservoir_sample(stream, 10, rng)) == sorted(stream)


def test_reservoir_sample_reproducible_with_same_seed():
    stream = list(range(50))
    k = 7
    a = reservoir_sample(stream, k, random.Random(123))
    b = reservoir_sample(stream, k, random.Random(123))
    assert a == b  # same seed -> same result
