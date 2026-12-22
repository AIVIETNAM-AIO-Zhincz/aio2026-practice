"""Bài luyện tập A04 — Amortized Analysis.

Tự cài thân các hàm. Chạy từ `dsa-practice/`:
    pytest advanced/A04_amortized
"""

from __future__ import annotations


def dynamic_array_total_cost(n: int) -> int:
    """Tổng chi phí khi append n phần tử vào mảng động (nhân đôi capacity).

    Mô hình chi phí: capacity khởi đầu 1.
        - append khi còn chỗ (size < capacity): chi phí 1 (ghi).
        - append khi đầy (size == capacity): cấp capacity*2, copy `size` phần tử
          (chi phí size) rồi ghi (chi phí 1) -> tổng size + 1.
    Trả về tổng chi phí của n lần append (n >= 0). Kỳ vọng: tổng <= 3n (khấu hao O(1)).
    """
    raise NotImplementedError("TODO: mô phỏng n append với capacity nhân đôi, cộng chi phí")


def binary_counter_total_flips(n: int) -> int:
    """Tổng số lần lật bit khi increment bộ đếm nhị phân n lần từ 0.

    Mỗi increment: lật các bit 1 ở đuôi về 0, rồi lật 1 bit 0 thành 1.
    Trả về tổng số lần lật (n >= 0). Công thức đóng: 2n - popcount(n).
    """
    raise NotImplementedError("TODO: mô phỏng n increment, đếm số bit lật")


def stack_ops_cost(ops: list[tuple]) -> int:
    """Tổng chi phí của một chuỗi thao tác stack.

    ops: list các tuple:
        ("push", x)      -> đẩy x, chi phí 1.
        ("pop",)         -> lấy 1 phần tử (nếu rỗng: chi phí 0), chi phí 1 nếu pop được.
        ("multipop", k)  -> lấy min(k, size) phần tử, chi phí = số phần tử thực sự pop.
    Trả về tổng chi phí thực. Kỳ vọng: tổng <= 2 * (số lần push) (khấu hao O(1)/op).
    """
    raise NotImplementedError("TODO: mô phỏng stack, cộng chi phí push/pop/multipop")
