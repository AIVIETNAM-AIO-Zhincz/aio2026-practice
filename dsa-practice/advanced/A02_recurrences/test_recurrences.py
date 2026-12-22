"""Test pytest cho A02 — Recurrences & Master Theorem.

Chạy: `pytest advanced/A02_recurrences` trong `dsa-practice/`.
"""

import pytest
from recurrences import master_case, master_theorem, recursion_tree_levels


# ---------------------------------------------------------------------------
# master_case
# ---------------------------------------------------------------------------
class TestMasterCase:
    def test_merge_sort_balanced(self) -> None:
        assert master_case(2, 2, 1) == 2  # p=1, c=1

    def test_binary_search_balanced(self) -> None:
        assert master_case(1, 2, 0) == 2  # p=0, c=0

    def test_leaves_dominate(self) -> None:
        assert master_case(4, 2, 1) == 1  # p=2, c=1 < p

    def test_root_dominates(self) -> None:
        assert master_case(2, 2, 2) == 3  # p=1, c=2 > p

    def test_three_subproblems(self) -> None:
        assert master_case(3, 2, 1) == 1  # p=log2(3)≈1.585 > 1


# ---------------------------------------------------------------------------
# master_theorem
# ---------------------------------------------------------------------------
class TestMasterTheorem:
    def test_merge_sort(self) -> None:
        assert master_theorem(2, 2, 1) == "Θ(n^1.0 log n)"

    def test_binary_search(self) -> None:
        assert master_theorem(1, 2, 0) == "Θ(log n)"

    def test_case1(self) -> None:
        assert master_theorem(4, 2, 1) == "Θ(n^2.0)"

    def test_case3(self) -> None:
        assert master_theorem(1, 2, 1) == "Θ(n^1)"


# ---------------------------------------------------------------------------
# recursion_tree_levels
# ---------------------------------------------------------------------------
class TestRecursionTreeLevels:
    @pytest.mark.parametrize(
        "b,n,expected",
        [
            (2, 8, 4),
            (3, 27, 4),
            (2, 1, 1),
            (2, 16, 5),
            (10, 1000, 4),
        ],
    )
    def test_levels(self, b: int, n: int, expected: int) -> None:
        assert recursion_tree_levels(b, n) == expected

    def test_invalid_n_raises(self) -> None:
        with pytest.raises(ValueError):
            recursion_tree_levels(2, 0)

    def test_invalid_b_raises(self) -> None:
        with pytest.raises(ValueError):
            recursion_tree_levels(1, 8)
