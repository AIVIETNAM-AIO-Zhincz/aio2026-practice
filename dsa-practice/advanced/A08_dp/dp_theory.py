from __future__ import annotations


def edit_distance(a: str, b: str) -> int:
    """Compute the Levenshtein distance between two strings.

    The minimum number of insertions / deletions / substitutions to turn ``a`` into ``b``.
    Target complexity: O(|a| * |b|) time.

    Args:
        a: The source string.
        b: The target string.

    Returns:
        The edit distance (a non-negative integer).
    """
    raise NotImplementedError


def longest_common_subsequence(a: str, b: str) -> int:
    """Return the length of the longest common subsequence (LCS) of two strings.

    A subsequence need not be contiguous but must keep the order.
    Target complexity: O(|a| * |b|) time.

    Args:
        a: The first string.
        b: The second string.

    Returns:
        The LCS length (a non-negative integer).
    """
    raise NotImplementedError


def tsp_bitmask(dist: list[list[int]]) -> int:
    """Minimum-cost Hamiltonian cycle starting and ending at vertex 0.

    Solve with bitmask DP (Held-Karp), suitable for small n (n <= ~12).
    Target complexity: O(2^n * n^2) time.

    Args:
        dist: A square n x n distance matrix, where dist[i][j] is the cost of going
            from vertex i to vertex j.

    Returns:
        The minimum cycle cost.
    """
    raise NotImplementedError
