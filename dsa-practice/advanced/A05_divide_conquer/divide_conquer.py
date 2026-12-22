from __future__ import annotations


def count_inversions(arr: list[int]) -> int:
    """Đếm số cặp nghịch thế (i < j mà arr[i] > arr[j]) bằng merge sort.

    Độ phức tạp O(n log n).

    Tham số:
        arr: mảng số nguyên đầu vào.

    Trả về:
        Số cặp nghịch thế trong mảng.
    """
    raise NotImplementedError("TODO: cài đặt đếm nghịch thế bằng merge sort O(n log n)")


def closest_pair_distance(points: list[tuple[float, float]]) -> float:
    """Khoảng cách Euclid nhỏ nhất giữa hai điểm bất kỳ trên mặt phẳng.

    Dùng chia-để-trị (chia theo x, xử lý dải giữa) để đạt O(n log n).

    Tham số:
        points: danh sách các điểm (x, y).

    Trả về:
        Khoảng cách Euclid nhỏ nhất giữa hai điểm khác nhau.
    """
    raise NotImplementedError("TODO: cài đặt closest pair O(n log n) bằng chia-để-trị")


def deterministic_select(arr: list[int], k: int) -> int:
    """Phần tử nhỏ thứ k (0-indexed) bằng median-of-medians.

    Đảm bảo O(n) trong trường hợp xấu nhất nhờ chọn pivot tất định (nhóm 5).

    Tham số:
        arr: mảng số nguyên đầu vào.
        k: thứ hạng cần tìm (0-indexed), 0 <= k < len(arr).

    Trả về:
        Phần tử nhỏ thứ k của mảng.
    """
    raise NotImplementedError("TODO: cài đặt deterministic_select bằng median-of-medians O(n)")
