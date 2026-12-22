from __future__ import annotations


def verify_cnf(clauses: list[list[int]], assignment: dict[int, bool]) -> bool:
    """Verifier for CNF formulas.

    Convention: each clause is a list of ints; a positive variable = x, a negative one = ¬x
    (for example [1, -2] means x1 ∨ ¬x2). ``assignment`` maps variable -> bool.

    Return True if EVERY clause is satisfied under the given assignment.
    The function runs in polynomial time, illustrating the verifiability
    of the class NP.

    Args:
        clauses: a list of clauses (each clause is a list of non-zero int literals).
        assignment: a dict mapping variable number (1..n) to True/False.

    Returns:
        True if the CNF formula is satisfied, otherwise False.
    """
    raise NotImplementedError


def brute_force_sat(clauses: list[list[int]], n_vars: int) -> dict[int, bool] | None:
    """Solve SAT by brute-forcing all 2^n assignments.

    Go through every possible assignment of variables 1..n_vars and return the first
    one that satisfies the formula. It illustrates the exponential O(2^n) cost of FINDING
    a solution, in contrast to the polynomial cost of verifying one.

    Args:
        clauses: the CNF formula (see the convention in ``verify_cnf``).
        n_vars: the number of variables (numbered 1..n_vars).

    Returns:
        A satisfying assignment dict if one exists, otherwise None.
    """
    raise NotImplementedError


def vertex_cover_2approx(n: int, edges: list[tuple[int, int]]) -> set[int]:
    """2-approximation algorithm for vertex cover.

    Loop: pick an uncovered edge, add BOTH of its endpoints to the cover,
    then treat every edge touching those two vertices as covered. The result is a valid
    vertex cover whose size is at most 2 times the optimum.

    Args:
        n: the number of vertices (numbered 0..n-1).
        edges: a list of edges (u, v).

    Returns:
        The set of vertices forming a vertex cover.
    """
    raise NotImplementedError
