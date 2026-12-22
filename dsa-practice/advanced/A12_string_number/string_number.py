from __future__ import annotations


def kmp_search(text: str, pattern: str) -> list[int]:
    """Trả về mọi chỉ số bắt đầu của pattern trong text bằng thuật toán
    Knuth-Morris-Pratt, độ phức tạp O(n + m).

    Nếu pattern rỗng thì trả về [] để đơn giản hoá quy ước.
    """
    raise NotImplementedError


def z_function(s: str) -> list[int]:
    """Trả về mảng Z của chuỗi s.

    z[i] là độ dài tiền tố chung dài nhất của s và hậu tố s[i:].
    Quy ước z[0] = 0. Độ phức tạp O(n).
    """
    raise NotImplementedError


def mod_pow(base: int, exp: int, mod: int) -> int:
    """Tính (base^exp) % mod bằng lũy thừa nhị phân (binary exponentiation),
    độ phức tạp O(log exp). Yêu cầu exp >= 0.
    """
    raise NotImplementedError


def sieve_primes(n: int) -> list[int]:
    """Trả về mọi số nguyên tố <= n bằng sàng Eratosthenes
    (Sieve of Eratosthenes).
    """
    raise NotImplementedError
