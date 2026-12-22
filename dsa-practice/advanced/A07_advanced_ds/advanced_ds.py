from __future__ import annotations


class UnionFind:
    """Disjoint Set Union với union by rank + path compression.

    Duy trì một họ tập hợp rời nhau trên các phần tử 0..n-1, hỗ trợ
    hợp nhất hai tập và kiểm tra hai phần tử có cùng tập hay không
    trong thời gian khấu hao gần hằng số O(alpha(n)).
    """

    def __init__(self, n: int) -> None:
        """Khởi tạo n tập, mỗi phần tử là một tập riêng."""
        self.parent: list[int] = list(range(n))
        self.rank: list[int] = [0] * n
        self.components: int = n

    def find(self, x: int) -> int:
        """Trả về đại diện (root) của tập chứa x, có nén đường đi."""
        raise NotImplementedError

    def union(self, x: int, y: int) -> None:
        """Hợp nhất hai tập chứa x và y theo rank."""
        raise NotImplementedError

    def connected(self, x: int, y: int) -> bool:
        """Trả về True nếu x và y thuộc cùng một tập."""
        raise NotImplementedError

    def count(self) -> int:
        """Trả về số thành phần liên thông (số tập rời nhau) hiện tại."""
        raise NotImplementedError


class FenwickTree:
    """Binary Indexed Tree (Fenwick) với API 0-indexed.

    Hỗ trợ point update và truy vấn tổng tiền tố / tổng đoạn,
    mỗi thao tác chạy trong O(log n).
    """

    def __init__(self, n: int) -> None:
        """Khởi tạo cây Fenwick cho mảng n phần tử, tất cả bằng 0."""
        self.n: int = n
        self.tree: list[int] = [0] * (n + 1)  # 1-indexed nội bộ

    def update(self, i: int, delta: int) -> None:
        """Cộng delta vào phần tử tại chỉ số i (0-indexed)."""
        raise NotImplementedError

    def prefix_sum(self, i: int) -> int:
        """Trả về tổng các phần tử trong đoạn [0..i] (0-indexed)."""
        raise NotImplementedError

    def range_sum(self, left: int, right: int) -> int:
        """Trả về tổng các phần tử trong đoạn [left..right] (0-indexed)."""
        raise NotImplementedError
