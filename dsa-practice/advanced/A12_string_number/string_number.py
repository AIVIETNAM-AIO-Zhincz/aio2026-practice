from __future__ import annotations


def kmp_search(text: str, pattern: str) -> list[int]:
    """Return every starting index of the pattern in the text using the
    Knuth-Morris-Pratt algorithm, with O(n + m) complexity.

    If the pattern is empty, return [] to keep the convention simple.
    """
    raise NotImplementedError


def z_function(s: str) -> list[int]:
    """Return the Z array of the string s.

    z[i] is the length of the longest common prefix of s and the suffix s[i:].
    By convention z[0] = 0. Complexity O(n).
    """
    raise NotImplementedError


def mod_pow(base: int, exp: int, mod: int) -> int:
    """Compute (base^exp) % mod with binary exponentiation,
    complexity O(log exp). Requires exp >= 0.
    """
    raise NotImplementedError


def sieve_primes(n: int) -> list[int]:
    """Return every prime <= n using the sieve of Eratosthenes
    (Sieve of Eratosthenes).
    """
    raise NotImplementedError
