from __future__ import annotations


class UnionFind:
    """Disjoint Set Union with union by rank + path compression.

    Maintains a family of disjoint sets over the elements 0..n-1, supporting
    merging two sets and checking whether two elements are in the same set
    in nearly constant amortized time, O(alpha(n)).
    """

    def __init__(self, n: int) -> None:
        """Create n sets, each element in its own set."""
        self.parent: list[int] = list(range(n))
        self.rank: list[int] = [0] * n
        self.components: int = n

    def find(self, x: int) -> int:
        """Return the representative (root) of the set containing x, with path compression."""
        raise NotImplementedError

    def union(self, x: int, y: int) -> None:
        """Merge the sets containing x and y by rank."""
        raise NotImplementedError

    def connected(self, x: int, y: int) -> bool:
        """Return True if x and y are in the same set."""
        raise NotImplementedError

    def count(self) -> int:
        """Return the current number of connected components (disjoint sets)."""
        raise NotImplementedError


class FenwickTree:
    """Binary Indexed Tree (Fenwick) with a 0-indexed API.

    Supports point update and prefix/range sum queries,
    each running in O(log n).
    """

    def __init__(self, n: int) -> None:
        """Create a Fenwick tree for an array of n elements, all zero."""
        self.n: int = n
        self.tree: list[int] = [0] * (n + 1)  # 1-indexed internally

    def update(self, i: int, delta: int) -> None:
        """Add delta to the element at index i (0-indexed)."""
        raise NotImplementedError

    def prefix_sum(self, i: int) -> int:
        """Return the sum of the elements in the range [0..i] (0-indexed)."""
        raise NotImplementedError

    def range_sum(self, left: int, right: int) -> int:
        """Return the sum of the elements in the range [left..right] (0-indexed)."""
        raise NotImplementedError
