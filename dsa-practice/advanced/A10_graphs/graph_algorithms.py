from __future__ import annotations


def dijkstra(n: int, edges: list[tuple[int, int, int]], src: int) -> list[float]:
    """Tìm khoảng cách ngắn nhất từ đỉnh ``src`` tới mọi đỉnh.

    Đồ thị CÓ HƯỚNG, trọng số KHÔNG ÂM. Mỗi phần tử ``edges`` là bộ
    ``(u, v, w)`` mô tả cạnh có hướng từ ``u`` tới ``v`` trọng số ``w``.

    Trả về mảng độ dài ``n``: phần tử thứ ``i`` là khoảng cách ngắn nhất từ
    ``src`` tới đỉnh ``i``; dùng ``float('inf')`` nếu không tới được.
    """
    raise NotImplementedError


def kruskal_mst(n: int, edges: list[tuple[int, int, int]]) -> int:
    """Tính tổng trọng số cây khung nhỏ nhất (Minimum Spanning Tree).

    Đồ thị VÔ HƯỚNG. Mỗi phần tử ``edges`` là bộ ``(u, v, w)`` mô tả cạnh
    vô hướng giữa ``u`` và ``v`` trọng số ``w``.

    Trả về tổng trọng số của cây khung nhỏ nhất.
    """
    raise NotImplementedError


def max_flow(n: int, edges: list[tuple[int, int, int]], s: int, t: int) -> int:
    """Tính luồng cực đại từ nguồn ``s`` đến đích ``t`` (Edmonds-Karp).

    Đồ thị CÓ HƯỚNG. Mỗi phần tử ``edges`` là bộ ``(u, v, capacity)`` mô tả
    cạnh có hướng từ ``u`` tới ``v`` với sức chứa ``capacity``.

    Trả về giá trị luồng cực đại từ ``s`` đến ``t``.
    """
    raise NotImplementedError
