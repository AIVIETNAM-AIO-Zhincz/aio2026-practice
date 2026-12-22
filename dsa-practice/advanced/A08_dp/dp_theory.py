from __future__ import annotations


def edit_distance(a: str, b: str) -> int:
    """Tính khoảng cách Levenshtein giữa hai chuỗi.

    Số phép chèn / xoá / thay tối thiểu để biến ``a`` thành ``b``.
    Độ phức tạp mong muốn: O(|a| * |b|) thời gian.

    Args:
        a: Chuỗi nguồn.
        b: Chuỗi đích.

    Returns:
        Khoảng cách chỉnh sửa (số nguyên không âm).
    """
    raise NotImplementedError


def longest_common_subsequence(a: str, b: str) -> int:
    """Trả về độ dài dãy con chung dài nhất (LCS) của hai chuỗi.

    Dãy con không nhất thiết liên tiếp nhưng phải giữ thứ tự.
    Độ phức tạp mong muốn: O(|a| * |b|) thời gian.

    Args:
        a: Chuỗi thứ nhất.
        b: Chuỗi thứ hai.

    Returns:
        Độ dài LCS (số nguyên không âm).
    """
    raise NotImplementedError


def tsp_bitmask(dist: list[list[int]]) -> int:
    """Chi phí chu trình Hamilton nhỏ nhất bắt đầu và kết thúc tại đỉnh 0.

    Giải bằng DP bitmask (Held-Karp), phù hợp n nhỏ (n <= ~12).
    Độ phức tạp mong muốn: O(2^n * n^2) thời gian.

    Args:
        dist: Ma trận khoảng cách vuông n x n, dist[i][j] là chi phí đi
            từ đỉnh i tới đỉnh j.

    Returns:
        Chi phí chu trình nhỏ nhất.
    """
    raise NotImplementedError
