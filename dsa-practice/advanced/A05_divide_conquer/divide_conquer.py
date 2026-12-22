from __future__ import annotations


def count_inversions(arr: list[int]) -> int:
    """Count inversion pairs (i < j with arr[i] > arr[j]) using merge sort.

    Time complexity O(n log n).

    Args:
        arr: the input integer array.

    Returns:
        The number of inversion pairs in the array.
    """
    raise NotImplementedError("TODO: count inversions with merge sort in O(n log n)")


def closest_pair_distance(points: list[tuple[float, float]]) -> float:
    """Smallest Euclidean distance between any two points in the plane.

    Use divide and conquer (split by x, handle the middle strip) to reach O(n log n).

    Args:
        points: a list of (x, y) points.

    Returns:
        The smallest Euclidean distance between two different points.
    """
    raise NotImplementedError("TODO: implement closest pair in O(n log n) with divide and conquer")


def deterministic_select(arr: list[int], k: int) -> int:
    """k-th smallest element (0-indexed) using median-of-medians.

    Guarantees worst-case O(n) by picking a deterministic pivot (groups of 5).

    Args:
        arr: the input integer array.
        k: the rank to find (0-indexed), 0 <= k < len(arr).

    Returns:
        The k-th smallest element of the array.
    """
    raise NotImplementedError("TODO: implement deterministic_select with median-of-medians in O(n)")
