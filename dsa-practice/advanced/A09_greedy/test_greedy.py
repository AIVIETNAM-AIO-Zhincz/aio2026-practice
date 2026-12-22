import pytest
from greedy import activity_selection, fractional_knapsack, huffman_cost


def test_activity_selection_empty():
    assert activity_selection([]) == 0


def test_activity_selection_single():
    assert activity_selection([(1, 2)]) == 1


def test_activity_selection_multiple():
    intervals = [(1, 2), (3, 4), (0, 6), (5, 7), (8, 9), (5, 9)]
    assert activity_selection(intervals) == 4


def test_huffman_cost_single():
    assert huffman_cost([1]) == 0


def test_huffman_cost_pair():
    assert huffman_cost([1, 1]) == 2


def test_huffman_cost_clrs_example():
    assert huffman_cost([5, 9, 12, 13, 16, 45]) == 224


def test_fractional_knapsack_basic():
    items = [(60, 10), (100, 20), (120, 30)]
    assert fractional_knapsack(items, 50) == pytest.approx(240.0)


def test_fractional_knapsack_zero_capacity():
    items = [(60, 10), (100, 20), (120, 30)]
    assert fractional_knapsack(items, 0) == 0.0
