"""Exercise A01 — Asymptotic Analysis.

Implement the function bodies yourself (they currently raise NotImplementedError). Run from the
`dsa-practice/`:  `pytest advanced/A01_asymptotic`
"""

from __future__ import annotations

from collections.abc import Callable, Sequence

# Order of growth classes (slowest to fastest) for dominant_term().
GROWTH_ORDER: list[str] = [
    "1",
    "log n",
    "n",
    "n log n",
    "n^2",
    "n^3",
    "2^n",
    "n!",
]


def verify_big_o(
    f: Callable[[int], float],
    g: Callable[[int], float],
    c: float,
    n0: int,
    n_max: int = 10_000,
) -> bool:
    """Check the Big-O definition over a finite range.

    Input:
        f, g : functions taking n (int) and returning a non-negative number.
        c    : constant > 0.
        n0   : where the check starts.
        n_max: where the check ends (default 10_000).
    Output:
        True if f(n) <= c*g(n) for EVERY n in [n0, n_max], otherwise False.
    Note: this is an empirical check over a finite range, not a proof.
    """
    raise NotImplementedError("TODO: check f(n) <= c*g(n) for every n in [n0, n_max]")


def dominant_term(terms: dict[str, float]) -> str:
    """Return the term with the LARGEST order of growth (the sum rule of Big-O).

    Input: a dict mapping term name -> coefficient, with term names from GROWTH_ORDER.
           Skip terms whose coefficient is 0 (or negative).
    Output: the dominant term name (str). If empty or no positive coefficient -> "1".
    Example: {"n^2": 1, "n": 100, "1": 5} -> "n^2".
    """
    raise NotImplementedError("TODO: return the term with the highest position in GROWTH_ORDER")


def classify_by_limit(
    f: Callable[[int], float],
    g: Callable[[int], float],
    ns: Sequence[int] = (1_000, 10_000, 100_000),
) -> str:
    """Classify the asymptotic relation of f to g using the ratio f(n)/g(n).

    Compute the ratio at the values in `ns` (increasing), then look at the trend at the largest n:
        - ratio -> 0            : return "o"      (f = o(g), strictly slower)
        - ratio -> constant > 0 : return "theta"  (f = Θ(g), same order)
        - ratio -> infinity     : return "omega"  (f = ω(g), strictly faster)
    Threshold hint: at the largest n, if the ratio is < 1e-6 -> "o"; > 1e6 -> "omega";
    otherwise -> "theta".
    """
    raise NotImplementedError("TODO: compute the ratio at large n, then classify as o/theta/omega")
