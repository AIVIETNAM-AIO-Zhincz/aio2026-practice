"""Bài luyện tập A01 — Asymptotic Analysis (phân tích tiệm cận).

Tự cài thân các hàm (đang là NotImplementedError). Chạy từ thư mục
`dsa-practice/`:  `pytest advanced/A01_asymptotic`
"""

from __future__ import annotations

from collections.abc import Callable, Sequence

# Thứ tự cấp tăng trưởng (từ chậm đến nhanh) cho dominant_term().
GROWTH_ORDER: list[str] = [
    "1",
    "log n",
    "n",
    "n log n",
    "n^2",
    "n^3",
    "2^n",
    "n!",
]


def verify_big_o(
    f: Callable[[int], float],
    g: Callable[[int], float],
    c: float,
    n0: int,
    n_max: int = 10_000,
) -> bool:
    """Kiểm chứng định nghĩa Big-O trên dải hữu hạn.

    Input:
        f, g : hàm nhận n (int) trả về số không âm.
        c    : hằng số > 0.
        n0   : ngưỡng bắt đầu kiểm.
        n_max: ngưỡng cuối (mặc định 10_000).
    Output:
        True nếu f(n) <= c*g(n) với MỌI n trong [n0, n_max], ngược lại False.
    Ghi chú: đây là kiểm chứng thực nghiệm trên dải hữu hạn, không phải chứng minh.
    """
    raise NotImplementedError("TODO: kiểm f(n) <= c*g(n) với mọi n trong [n0, n_max]")


def dominant_term(terms: dict[str, float]) -> str:
    """Trả về hạng có cấp tăng trưởng LỚN NHẤT (quy tắc tổng của Big-O).

    Input: dict ánh xạ tên-hạng -> hệ số, tên-hạng nằm trong GROWTH_ORDER.
           Bỏ qua hạng có hệ số 0 (hoặc âm).
    Output: tên hạng trội (str). Nếu rỗng/không có hạng hệ số dương -> "1".
    Ví dụ: {"n^2": 1, "n": 100, "1": 5} -> "n^2".
    """
    raise NotImplementedError("TODO: trả hạng có vị trí lớn nhất trong GROWTH_ORDER")


def classify_by_limit(
    f: Callable[[int], float],
    g: Callable[[int], float],
    ns: Sequence[int] = (1_000, 10_000, 100_000),
) -> str:
    """Phân loại quan hệ tiệm cận của f so với g bằng tỉ số f(n)/g(n).

    Tính tỉ số tại các n trong `ns` (tăng dần) rồi nhìn xu hướng tại n lớn nhất:
        - tỉ số -> 0           : trả "o"      (f = o(g), chậm hơn hẳn)
        - tỉ số -> hằng số > 0 : trả "theta"  (f = Θ(g), cùng cấp)
        - tỉ số -> vô cùng     : trả "omega"  (f = ω(g), nhanh hơn hẳn)
    Gợi ý ngưỡng: tại n lớn nhất, nếu tỉ số < 1e-6 -> "o"; > 1e6 -> "omega";
    còn lại -> "theta".
    """
    raise NotImplementedError("TODO: tính tỉ số tại n lớn rồi phân loại o/theta/omega")
