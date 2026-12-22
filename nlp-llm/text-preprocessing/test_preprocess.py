"""Tests for the text preprocessing pipeline (preprocess.py)."""

import unicodedata

from preprocess import (
    normalize_unicode,
    preprocess,
    remove_punctuation,
    remove_stopwords,
    tokenize,
)


def test_normalize_unicode_nfc_nfd_equal() -> None:
    """The NFD and NFC forms of the same character must normalise to the same string."""
    nfc = "é"
    nfd = unicodedata.normalize("NFD", nfc)
    assert nfc != nfd  # different at the byte level
    assert normalize_unicode(nfd) == normalize_unicode(nfc)


def test_remove_punctuation_collapses_whitespace() -> None:
    assert remove_punctuation("Great!!!   :)  stuff") == "Great stuff"


def test_tokenize_splits_on_whitespace() -> None:
    assert tokenize("i study ai") == ["i", "study", "ai"]


def test_remove_stopwords() -> None:
    assert remove_stopwords(["the", "cat"], frozenset({"the"})) == ["cat"]


def test_preprocess_normal_case() -> None:
    """The full pipeline on a noisy English sentence."""
    raw = "The cats are RUNNING quickly!!! :)"
    assert preprocess(raw) == ["cats", "running", "quickly"]


def test_preprocess_edge_case() -> None:
    """An empty string or punctuation only -> an empty list."""
    assert preprocess("") == []
    assert preprocess("!!! ???") == []
