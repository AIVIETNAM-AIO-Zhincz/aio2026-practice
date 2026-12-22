"""Bài luyện tập A03 — Correctness & Proofs.

Mỗi hàm có một BẤT BIẾN rõ ràng; tự cài cho test xanh. Chạy từ `dsa-practice/`:
    pytest advanced/A03_correctness
"""

from __future__ import annotations


def euclid_gcd(a: int, b: int) -> int:
    """Ước chung lớn nhất bằng thuật toán Euclid.

    Bất biến vòng lặp: gcd(a, b) không đổi sau mỗi bước (a, b) <- (b, a % b).
    Tính dừng: |b| giảm thực sự về 0. Trả gcd không âm. (a, b có thể âm.)
    """
    raise NotImplementedError("TODO: while b: a, b = b, a % b ; trả abs(a)")


def fast_power(base: int, exp: int) -> int:
    """Luỹ thừa nhanh base^exp (exp >= 0) bằng bình phương liên tiếp — O(log exp).

    Bất biến: result * (base ** exp) = giá trị ban đầu base0 ** exp0.
    (ValueError nếu exp < 0.)
    """
    raise NotImplementedError("TODO: squaring — khi exp lẻ nhân result, bình phương base, exp//=2")


def dutch_flag_partition(arr: list[int], pivot: int) -> list[int]:
    """Phân hoạch 3 phần quanh pivot: [phần < pivot] [phần == pivot] [phần > pivot].

    Trả về DANH SÁCH MỚI là một HOÁN VỊ của arr, đã phân hoạch đúng thứ tự 3 nhóm.
    Bất biến (cách cài 3 con trỏ low/mid/high): mọi phần tử đã xét được đặt đúng nhóm.
    """
    raise NotImplementedError("TODO: phân hoạch 3 nhóm <, ==, > pivot (Dutch national flag)")
