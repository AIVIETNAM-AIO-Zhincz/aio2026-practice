from __future__ import annotations

import random


def randomized_quicksort(arr: list[int]) -> list[int]:
    """Sắp xếp tăng dần bằng Quicksort với pivot chọn ngẫu nhiên.

    Trả về một list MỚI đã sắp tăng dần; KHÔNG được sửa ``arr`` gốc.

    Args:
        arr: danh sách số nguyên đầu vào (giữ nguyên không đổi).

    Returns:
        Danh sách mới chứa các phần tử của ``arr`` theo thứ tự tăng dần.
    """
    raise NotImplementedError


def quickselect(arr: list[int], k: int) -> int:
    """Tìm phần tử nhỏ thứ ``k`` (0-indexed) bằng Quickselect.

    Pivot chọn ngẫu nhiên, chỉ đệ quy vào một phía nên kỳ vọng O(n).
    Ví dụ k=0 trả về phần tử nhỏ nhất, k=len(arr)-1 trả về lớn nhất.

    Args:
        arr: danh sách số nguyên (có thể có phần tử trùng).
        k: hạng cần tìm, 0-indexed (0 <= k < len(arr)).

    Returns:
        Phần tử đứng ở vị trí ``k`` nếu ``arr`` được sắp tăng dần.
    """
    raise NotImplementedError


def reservoir_sample(stream: list[int], k: int, rng: random.Random) -> list[int]:
    """Lấy ngẫu nhiên đồng đều ``k`` phần tử từ ``stream`` (Algorithm R).

    Duyệt stream một lần, dùng bộ nhớ O(k). Phải dùng ``rng`` được truyền
    vào (không dùng module ``random`` toàn cục) để kết quả tái lập được.

    Args:
        stream: luồng số nguyên đầu vào.
        k: số phần tử cần lấy mẫu.
        rng: bộ sinh ngẫu nhiên (random.Random) dùng cho mọi quyết định.

    Returns:
        Danh sách k phần tử lấy mẫu; nếu ``k`` >= len(stream) thì trả về
        toàn bộ phần tử của stream.
    """
    raise NotImplementedError
