from __future__ import annotations


def activity_selection(intervals: list[tuple[int, int]]) -> int:
    """Return the maximum number of non-overlapping activities (start, end).

    Use a greedy strategy: sort by end time ascending, then pick the first activity
    that is compatible with the one just chosen
    (start >= the previous activity's end).
    """
    raise NotImplementedError


def huffman_cost(freqs: list[int]) -> int:
    """Return the total cost of an optimal Huffman encoding.

    Cost = the sum of (frequency x depth) over the symbols, which equals the sum of all
    the merges when building the Huffman tree with a priority queue (min-heap): each
    step takes the two smallest-frequency nodes, merges them and adds the total to the cost.
    """
    raise NotImplementedError


def fractional_knapsack(items: list[tuple[int, int]], capacity: int) -> float:
    """Return the maximum value obtainable in the fractional knapsack problem.

    items = (value, weight). You may take a fraction of an item. Use greedy:
    sort items by value/weight ratio descending and fill the bag in that order;
    the last item may be taken only partially so it fits the capacity exactly.
    """
    raise NotImplementedError
