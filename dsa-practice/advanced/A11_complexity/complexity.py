from __future__ import annotations


def verify_cnf(clauses: list[list[int]], assignment: dict[int, bool]) -> bool:
    """Verifier cho công thức CNF.

    Quy ước: mỗi clause là một list các int; biến dương = x, biến âm = ¬x
    (ví dụ [1, -2] nghĩa là x1 ∨ ¬x2). ``assignment`` ánh xạ biến -> giá trị bool.

    Trả về True nếu MỌI clause đều thoả mãn dưới phép gán đã cho.
    Hàm chạy trong thời gian đa thức, minh hoạ khả năng kiểm chứng (verify)
    của lớp NP.

    Args:
        clauses: danh sách các clause (mỗi clause là list literal int khác 0).
        assignment: dict ánh xạ số hiệu biến (1..n) sang giá trị True/False.

    Returns:
        True nếu công thức CNF được thoả mãn, ngược lại False.
    """
    raise NotImplementedError


def brute_force_sat(clauses: list[list[int]], n_vars: int) -> dict[int, bool] | None:
    """Giải SAT bằng vét cạn toàn bộ 2^n phép gán.

    Duyệt mọi phép gán có thể của các biến 1..n_vars và trả về phép gán đầu
    tiên làm thoả mãn công thức. Minh hoạ chi phí mũ O(2^n) của việc TÌM lời
    giải, đối lập với chi phí đa thức của việc kiểm chứng.

    Args:
        clauses: công thức CNF (xem quy ước ở ``verify_cnf``).
        n_vars: số lượng biến (biến được đánh số 1..n_vars).

    Returns:
        Một dict gán thoả mãn nếu tồn tại, ngược lại None.
    """
    raise NotImplementedError


def vertex_cover_2approx(n: int, edges: list[tuple[int, int]]) -> set[int]:
    """Thuật toán phủ đỉnh (vertex cover) 2-xấp-xỉ.

    Lặp: chọn một cạnh chưa được phủ, thêm CẢ hai đỉnh của nó vào tập phủ,
    rồi coi như mọi cạnh kề hai đỉnh đó đã được phủ. Kết quả là một phủ đỉnh
    hợp lệ với kích thước không vượt quá 2 lần tối ưu.

    Args:
        n: số đỉnh (đỉnh được đánh số 0..n-1).
        edges: danh sách các cạnh (u, v).

    Returns:
        Tập các đỉnh tạo thành một phủ đỉnh.
    """
    raise NotImplementedError
