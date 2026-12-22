"""Exercise A02 — Recurrences & Master Theorem.

Implement the function bodies yourself (they raise NotImplementedError for now). Run from
`dsa-practice/`:
    pytest advanced/A02_recurrences
"""

from __future__ import annotations


def master_case(a: int, b: int, c: float) -> int:
    """Find the CASE of the Master Theorem for T(n) = a·T(n/b) + Θ(n^c).

    Let p = log_b(a). Return:
        1  if c < p   (leaves dominate)             → Θ(n^p)
        2  if c == p  (balanced)                    → Θ(n^p · log n)
        3  if c > p   (the root's merge dominates)  → Θ(n^c)
    Use a small tolerance (e.g. 1e-9) when comparing c with p, since p is a float.
    """
    raise NotImplementedError("TODO: compare c with p = log_b(a), return 1/2/3")


def master_theorem(a: int, b: int, c: float) -> str:
    """Solve T(n) = a·T(n/b) + Θ(n^c) and return the readable (canonical) Θ form.

    Formatting rules (p = log_b(a), rounded to 3 digits):
        - case 1: "Θ(n^{p})"
        - case 2: "Θ(n^{p} log n)", but if p == 0 then "Θ(log n)"
        - case 3: "Θ(n^{c})"
    Examples: (2,2,1)->"Θ(n^1.0 log n)"; (1,2,0)->"Θ(log n)";
           (4,2,1)->"Θ(n^2.0)"; (1,2,1)->"Θ(n^1)".
    """
    raise NotImplementedError("TODO: use master_case, then format the Θ string")


def recursion_tree_levels(b: int, n: int) -> int:
    """Number of levels in the recursion tree when each level divides the size by b down to 1.

    Equals ⌊log_b(n)⌋ + 1 for n >= 1 (counting both the root level and the leaf level of size 1).
    Examples: (2, 8) -> 4 (8→4→2→1); (3, 27) -> 4; (2, 1) -> 1; (2, 16) -> 5.
    (ValueError if n < 1 or b < 2.)
    """
    raise NotImplementedError("TODO: return ⌊log_b(n)⌋ + 1, check the edge cases")
