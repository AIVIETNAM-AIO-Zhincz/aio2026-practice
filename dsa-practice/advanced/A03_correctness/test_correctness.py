"""Pytest tests for A03 — Correctness & Proofs (property-based)."""

import math
import random

import pytest
from correctness import dutch_flag_partition, euclid_gcd, fast_power


class TestEuclidGcd:
    def test_basic(self) -> None:
        assert euclid_gcd(12, 8) == 4
        assert euclid_gcd(17, 5) == 1
        assert euclid_gcd(100, 0) == 100
        assert euclid_gcd(0, 0) == 0

    def test_against_math_gcd_random(self) -> None:
        for _ in range(500):
            a = random.randint(0, 10_000)
            b = random.randint(0, 10_000)
            assert euclid_gcd(a, b) == math.gcd(a, b)


class TestFastPower:
    def test_basic(self) -> None:
        assert fast_power(2, 0) == 1
        assert fast_power(2, 10) == 1024
        assert fast_power(5, 3) == 125
        assert fast_power(7, 1) == 7

    def test_against_builtin_random(self) -> None:
        for _ in range(200):
            base = random.randint(-10, 10)
            exp = random.randint(0, 20)
            assert fast_power(base, exp) == base**exp

    def test_negative_exp_raises(self) -> None:
        with pytest.raises(ValueError):
            fast_power(2, -1)


class TestDutchFlagPartition:
    def _check(self, arr: list[int], pivot: int) -> None:
        out = dutch_flag_partition(arr, pivot)
        # 1) it is a permutation of the input
        assert sorted(out) == sorted(arr)
        # 2) it is partitioned: <pivot ... ==pivot ... >pivot
        groups = [0 if x < pivot else (1 if x == pivot else 2) for x in out]
        assert groups == sorted(groups)

    def test_examples(self) -> None:
        self._check([3, 1, 2, 3, 1, 2, 3], 2)
        self._check([], 5)
        self._check([5, 5, 5], 5)
        self._check([9, 8, 7], 5)  # all > pivot

    def test_random(self) -> None:
        for _ in range(300):
            arr = [random.randint(0, 9) for _ in range(random.randint(0, 30))]
            self._check(arr, random.randint(0, 9))
