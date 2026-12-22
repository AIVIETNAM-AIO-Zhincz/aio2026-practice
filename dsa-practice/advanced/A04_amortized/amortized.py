"""Exercise A04 — Amortized Analysis.

Implement the function bodies yourself. Run from `dsa-practice/`:
    pytest advanced/A04_amortized
"""

from __future__ import annotations


def dynamic_array_total_cost(n: int) -> int:
    """Total cost of appending n elements to a dynamic array (capacity doubling).

    Cost model: initial capacity is 1.
        - append when there is room (size < capacity): cost 1 (the write).
        - append when full (size == capacity): allocate capacity*2, copy `size` elements
          (cost size) then write (cost 1) -> total size + 1.
    Return the total cost of n appends (n >= 0). Expected: total <= 3n (amortized O(1)).
    """
    raise NotImplementedError("TODO: simulate n appends with capacity doubling, add up the cost")


def binary_counter_total_flips(n: int) -> int:
    """Total number of bit flips when incrementing a binary counter n times from 0.

    Each increment: flip the trailing 1 bits to 0, then flip one 0 bit to 1.
    Return the total number of flips (n >= 0). Closed form: 2n - popcount(n).
    """
    raise NotImplementedError("TODO: simulate n increments, count the flipped bits")


def stack_ops_cost(ops: list[tuple]) -> int:
    """Total cost of a sequence of stack operations.

    ops: a list of tuples:
        ("push", x)      -> push x, cost 1.
        ("pop",)         -> take one element (if empty: cost 0), cost 1 if something was popped.
        ("multipop", k)  -> take min(k, size) elements, cost = number of elements popped.
    Return the real total cost. Expected: total <= 2 * (number of pushes) (amortized O(1)/op).
    """
    raise NotImplementedError("TODO: simulate the stack, add up push/pop/multipop costs")
