"""Exercise A03 — Correctness & Proofs.

Each function has a clear INVARIANT; implement them to turn the tests green. Run from
`dsa-practice/`:
    pytest advanced/A03_correctness
"""

from __future__ import annotations


def euclid_gcd(a: int, b: int) -> int:
    """Greatest common divisor with Euclid's algorithm.

    Loop invariant: gcd(a, b) doesn't change after each step (a, b) <- (b, a % b).
    Termination: |b| strictly decreases to 0. Returns a non-negative gcd. (a and b may be negative.)
    """
    raise NotImplementedError("TODO: while b: a, b = b, a % b ; return abs(a)")


def fast_power(base: int, exp: int) -> int:
    """Fast exponentiation base^exp (exp >= 0) by repeated squaring — O(log exp).

    Invariant: result * (base ** exp) = the original base0 ** exp0.
    (ValueError if exp < 0.)
    """
    raise NotImplementedError(
        "TODO: squaring — when exp is odd multiply into result, square base, exp//=2"
    )


def dutch_flag_partition(arr: list[int], pivot: int) -> list[int]:
    """Three-way partition around a pivot: [part < pivot] [part == pivot] [part > pivot].

    Return a NEW LIST that is a PERMUTATION of arr, partitioned into the three groups in order.
    Invariant (three-pointer low/mid/high approach): every element examined so far sits in
    the right group.
    """
    raise NotImplementedError("TODO: three-way partition <, ==, > pivot (Dutch national flag)")
