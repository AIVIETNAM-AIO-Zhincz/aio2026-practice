"""Pytest tests for A04 — Amortized Analysis."""

import pytest
from amortized import binary_counter_total_flips, dynamic_array_total_cost, stack_ops_cost


class TestDynamicArrayTotalCost:
    @pytest.mark.parametrize("n", [0, 1, 10, 100, 1000])
    def test_amortized_O1(self, n: int) -> None:
        cost = dynamic_array_total_cost(n)
        assert n <= cost <= 3 * n  # amortized O(1): total < 3n

    def test_small_exact(self) -> None:
        # capacity 1: a1 write(1)=1; a2 full->copy1+write1=2; a3 full(cap2)->copy2+write1=3
        assert dynamic_array_total_cost(0) == 0
        assert dynamic_array_total_cost(1) == 1
        assert dynamic_array_total_cost(2) == 3
        assert dynamic_array_total_cost(3) == 6


class TestBinaryCounterTotalFlips:
    @pytest.mark.parametrize("n", [0, 1, 2, 3, 7, 16, 1000])
    def test_closed_form(self, n: int) -> None:
        assert binary_counter_total_flips(n) == 2 * n - bin(n).count("1")

    def test_amortized_under_2n(self) -> None:
        for n in (1, 10, 100, 1000):
            assert binary_counter_total_flips(n) < 2 * n


class TestStackOpsCost:
    def test_example(self) -> None:
        ops = [("push", 1), ("push", 2), ("push", 3), ("multipop", 2), ("push", 4), ("pop",)]
        # push×4 = 4 ; multipop(2) pops 2 = 2 ; pop = 1 -> total 7
        assert stack_ops_cost(ops) == 7

    def test_multipop_more_than_size(self) -> None:
        ops = [("push", 1), ("push", 2), ("multipop", 5)]
        # multipop(5) can only pop 2 -> cost 2 ; push×2 -> total 4
        assert stack_ops_cost(ops) == 4

    def test_pop_empty_is_free(self) -> None:
        assert stack_ops_cost([("pop",), ("multipop", 3)]) == 0

    def test_amortized_bound(self) -> None:
        import random

        ops = []
        pushes = 0
        for _ in range(500):
            r = random.random()
            if r < 0.6:
                ops.append(("push", 1))
                pushes += 1
            elif r < 0.8:
                ops.append(("pop",))
            else:
                ops.append(("multipop", random.randint(1, 5)))
        assert stack_ops_cost(ops) <= 2 * pushes
