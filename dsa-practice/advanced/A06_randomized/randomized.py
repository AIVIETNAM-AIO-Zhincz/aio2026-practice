from __future__ import annotations

import random


def randomized_quicksort(arr: list[int]) -> list[int]:
    """Sort ascending with Quicksort using a randomly chosen pivot.

    Return a NEW list sorted ascending; you must NOT modify the original ``arr``.

    Args:
        arr: the input list of integers (left unchanged).

    Returns:
        A new list holding the elements of ``arr`` in ascending order.
    """
    raise NotImplementedError


def quickselect(arr: list[int], k: int) -> int:
    """Find the ``k``-th smallest element (0-indexed) with Quickselect.

    The pivot is random and we only recurse into one side, so expected time is O(n).
    For example k=0 returns the smallest, k=len(arr)-1 returns the largest.

    Args:
        arr: a list of integers (duplicates allowed).
        k: the rank to find, 0-indexed (0 <= k < len(arr)).

    Returns:
        The element that would sit at position ``k`` if ``arr`` were sorted ascending.
    """
    raise NotImplementedError


def reservoir_sample(stream: list[int], k: int, rng: random.Random) -> list[int]:
    """Uniformly sample ``k`` elements from ``stream`` (Algorithm R).

    Walk the stream once, using O(k) memory. Use the ``rng`` that is passed in
    (not the global ``random`` module) so results are reproducible.

    Args:
        stream: the input stream of integers.
        k: how many elements to sample.
        rng: the random generator (random.Random) used for every random decision.

    Returns:
        A list of k sampled elements; if ``k`` >= len(stream), return
        every element of the stream.
    """
    raise NotImplementedError
