import pytest
from complexity import brute_force_sat, verify_cnf, vertex_cover_2approx


def is_valid_cover(cover, edges):
    """A valid vertex cover: every edge has at least one endpoint in the set."""
    return all(u in cover or v in cover for u, v in edges)


# --- verify_cnf -----------------------------------------------------------


def test_verify_cnf_unsatisfied():
    clauses = [[1, -2], [2, 3]]
    # clause [2, 3] = x2 ∨ x3; with x2=False, x3=False -> false
    assignment = {1: True, 2: False, 3: False}
    assert verify_cnf(clauses, assignment) is False


def test_verify_cnf_satisfied():
    clauses = [[1, -2], [2, 3]]
    assignment = {1: True, 2: True, 3: True}
    assert verify_cnf(clauses, assignment) is True


# --- brute_force_sat ------------------------------------------------------


def test_brute_force_sat_unsatisfiable():
    # x1 ∧ ¬x1 -> contradiction, can't be satisfied
    assert brute_force_sat([[1], [-1]], 1) is None


def test_brute_force_sat_finds_satisfying_assignment():
    clauses = [[1, 2], [-1, 2]]
    result = brute_force_sat(clauses, 2)
    assert result is not None
    assert verify_cnf(clauses, result) is True


# --- vertex_cover_2approx -------------------------------------------------


@pytest.mark.parametrize(
    "n, edges",
    [
        (4, [(0, 1), (1, 2), (2, 3)]),
        (3, [(0, 1), (1, 2), (0, 2)]),  # triangle
        (2, [(0, 1)]),
        (1, []),
    ],
)
def test_vertex_cover_valid_and_within_ratio(n, edges):
    cover = vertex_cover_2approx(n, edges)
    # 1) it is a valid cover
    assert is_valid_cover(cover, edges)
    # 2) approximation ratio: |C| <= 2 * number of chosen edges <= 2 * |edges|
    assert len(cover) <= 2 * len(edges)
