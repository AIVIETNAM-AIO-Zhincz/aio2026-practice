from string_number import kmp_search, mod_pow, sieve_primes, z_function


def test_kmp_search_overlapping_pairs():
    assert kmp_search("ababab", "ab") == [0, 2, 4]


def test_kmp_search_overlapping_runs():
    assert kmp_search("aaaa", "aa") == [0, 1, 2]


def test_kmp_search_not_found():
    assert kmp_search("abc", "x") == []


def test_kmp_search_empty_pattern():
    assert kmp_search("abc", "") == []


def test_z_function_repeated():
    assert z_function("aaaa") == [0, 3, 2, 1]


def test_z_function_palindrome_like():
    assert z_function("abacaba") == [0, 0, 1, 0, 3, 0, 1]


def test_mod_pow_basic():
    assert mod_pow(2, 10, 1000) == 24


def test_mod_pow_zero_exponent():
    assert mod_pow(3, 0, 7) == 1


def test_mod_pow_large_mod():
    assert mod_pow(2, 5, 1000000007) == 32


def test_mod_pow_matches_builtin():
    assert mod_pow(7, 256, 13) == pow(7, 256, 13)


def test_sieve_primes_ten():
    assert sieve_primes(10) == [2, 3, 5, 7]


def test_sieve_primes_one():
    assert sieve_primes(1) == []


def test_sieve_primes_two():
    assert sieve_primes(2) == [2]


def test_sieve_primes_thirty():
    assert sieve_primes(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
