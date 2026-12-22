"""Pytest tests for A01 — Asymptotic Analysis.

Run: `pytest advanced/A01_asymptotic` from the `dsa-practice/` folder.
"""

from asymptotic import classify_by_limit, dominant_term, verify_big_o


# ---------------------------------------------------------------------------
# verify_big_o
# ---------------------------------------------------------------------------
class TestVerifyBigO:
    def test_linear_holds_with_constant(self) -> None:
        # 3n <= 3*n for all n -> True
        assert verify_big_o(lambda n: 3 * n, lambda n: n, c=3, n0=1, n_max=1000) is True

    def test_linear_fails_with_too_small_constant(self) -> None:
        # 3n <= 2*n is false -> False
        assert verify_big_o(lambda n: 3 * n, lambda n: n, c=2, n0=1, n_max=1000) is False

    def test_quadratic_not_O_of_linear(self) -> None:
        # n^2 <= c*n fails once n is large enough -> False
        assert verify_big_o(lambda n: n * n, lambda n: n, c=100, n0=1, n_max=1000) is False

    def test_half_n2_minus_3n_is_O_n2(self) -> None:
        # ½n² − 3n <= ½·n² with n0 = 7 -> True

        def f(n: float) -> float:
            return 0.5 * n * n - 3 * n

        assert verify_big_o(f, lambda n: n * n, c=0.5, n0=7, n_max=2000) is True


# ---------------------------------------------------------------------------
# dominant_term
# ---------------------------------------------------------------------------
class TestDominantTerm:
    def test_quadratic_dominates(self) -> None:
        assert dominant_term({"n^2": 1, "n": 100, "1": 5}) == "n^2"

    def test_log_over_constant(self) -> None:
        assert dominant_term({"log n": 2, "1": 9}) == "log n"

    def test_exponential_over_polynomial(self) -> None:
        assert dominant_term({"2^n": 1, "n^3": 50}) == "2^n"

    def test_ignores_zero_coefficient(self) -> None:
        # n^3 has coefficient 0 -> skipped, so n remains
        assert dominant_term({"n^3": 0, "n": 4}) == "n"

    def test_empty_returns_constant(self) -> None:
        assert dominant_term({}) == "1"


# ---------------------------------------------------------------------------
# classify_by_limit
# ---------------------------------------------------------------------------
class TestClassifyByLimit:
    def test_same_order_is_theta(self) -> None:
        assert classify_by_limit(lambda n: 5 * n, lambda n: n) == "theta"

    def test_slower_is_little_o(self) -> None:
        # n / n^2 -> 0
        assert classify_by_limit(lambda n: n, lambda n: n * n) == "o"

    def test_faster_is_omega(self) -> None:
        # n^2 / n -> infinity
        assert classify_by_limit(lambda n: n * n, lambda n: n) == "omega"
