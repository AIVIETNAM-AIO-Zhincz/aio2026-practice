"""Bài luyện tập A02 — Recurrences & Master Theorem.

Tự cài thân các hàm (đang là NotImplementedError). Chạy từ `dsa-practice/`:
    pytest advanced/A02_recurrences
"""

from __future__ import annotations


def master_case(a: int, b: int, c: float) -> int:
    """Xác định TRƯỜNG HỢP của Định lý thợ cho T(n) = a·T(n/b) + Θ(n^c).

    Đặt p = log_b(a). Trả về:
        1  nếu c < p   (lá chiếm ưu thế)        → Θ(n^p)
        2  nếu c == p  (cân bằng)               → Θ(n^p · log n)
        3  nếu c > p   (gộp ở gốc chiếm ưu thế) → Θ(n^c)
    Dùng dung sai nhỏ (vd 1e-9) khi so c với p vì p là số thực.
    """
    raise NotImplementedError("TODO: so c với p = log_b(a), trả 1/2/3")


def master_theorem(a: int, b: int, c: float) -> str:
    """Giải T(n) = a·T(n/b) + Θ(n^c), trả dạng Θ đọc được (canonical).

    Quy ước định dạng (p = log_b(a), làm tròn 3 chữ số):
        - case 1: "Θ(n^{p})"
        - case 2: "Θ(n^{p} log n)", nhưng nếu p == 0 thì "Θ(log n)"
        - case 3: "Θ(n^{c})"
    Ví dụ: (2,2,1)->"Θ(n^1.0 log n)"; (1,2,0)->"Θ(log n)";
           (4,2,1)->"Θ(n^2.0)"; (1,2,1)->"Θ(n^1)".
    """
    raise NotImplementedError("TODO: dựa master_case rồi format chuỗi Θ")


def recursion_tree_levels(b: int, n: int) -> int:
    """Số tầng của cây đệ quy khi mỗi tầng chia kích thước cho b đến khi còn 1.

    Bằng ⌊log_b(n)⌋ + 1 với n >= 1 (tính cả tầng gốc lẫn tầng lá cỡ 1).
    Ví dụ: (2, 8) -> 4 (8→4→2→1); (3, 27) -> 4; (2, 1) -> 1; (2, 16) -> 5.
    (ValueError nếu n < 1 hoặc b < 2.)
    """
    raise NotImplementedError("TODO: trả ⌊log_b(n)⌋ + 1, kiểm biên")
