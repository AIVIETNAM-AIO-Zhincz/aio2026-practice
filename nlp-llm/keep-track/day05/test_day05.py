"""Tests for ngram_lm. Run: pytest -q"""

import pytest
from ngram_lm import build_model, generate, next_token_probs, predict_next, tokenize

TOKENS = tokenize("a b c a b d a b c")  # "a b" is followed by c, c, d


def test_tokenize():
    assert tokenize("Little  By Little") == ["little", "by", "little"]


def test_build_counts_correctly():
    model = build_model(TOKENS, n=3)  # 2 context words
    # after "a b": c appears 2 times, d once
    assert model[("a", "b")] == {"c": 2, "d": 1}


def test_next_token_probs_sorted_and_sum_to_1():
    model = build_model(TOKENS, n=3)
    probs = next_token_probs(model, ["a", "b"])
    assert probs[0] == ("c", pytest.approx(2 / 3))  # the highest comes first
    assert sum(p for _, p in probs) == pytest.approx(1.0)


def test_predict_next_picks_highest():
    model = build_model(TOKENS, n=3)
    assert predict_next(model, ["a", "b"]) == "c"


def test_unknown_context_returns_none():
    model = build_model(TOKENS, n=3)
    assert predict_next(model, ["x", "y"]) is None
    assert next_token_probs(model, ["x", "y"]) == []


def test_n_less_than_2_raises():
    with pytest.raises(ValueError):
        build_model(TOKENS, n=1)


def test_generate_stops_on_unknown_context():
    model = build_model(tokenize("a b c d"), n=2)  # a linear chain, 1 context word
    # a->b->c->d, at "d" there's no next word -> stop even though 10 words were requested
    assert generate(model, ["a"], length=10) == ["a", "b", "c", "d"]
