from __future__ import annotations


def activity_selection(intervals: list[tuple[int, int]]) -> int:
    """Trả về số hoạt động (start, end) tối đa không chồng lấp.

    Dùng chiến lược tham lam (greedy): sắp xếp theo thời gian kết thúc (end
    time) tăng dần, rồi lần lượt chọn hoạt động đầu tiên tương thích với
    hoạt động vừa chọn (start >= end của hoạt động trước).
    """
    raise NotImplementedError


def huffman_cost(freqs: list[int]) -> int:
    """Trả về tổng chi phí mã hoá Huffman tối ưu.

    Chi phí = tổng (tần suất x độ sâu) của các ký tự, đúng bằng tổng tất cả
    các lần gộp khi xây cây Huffman bằng hàng đợi ưu tiên (min-heap): mỗi
    bước lấy ra hai nút tần suất nhỏ nhất, gộp lại và cộng tổng vào chi phí.
    """
    raise NotImplementedError


def fractional_knapsack(items: list[tuple[int, int]], capacity: int) -> float:
    """Trả về giá trị lớn nhất lấy được từ bài toán cái túi phân số.

    items = (value, weight). Được phép lấy phần lẻ của một món. Dùng greedy:
    sắp các món theo tỉ lệ value/weight giảm dần và lấp đầy túi lần lượt;
    món cuối có thể chỉ lấy một phần để vừa đúng sức chứa (capacity).
    """
    raise NotImplementedError
