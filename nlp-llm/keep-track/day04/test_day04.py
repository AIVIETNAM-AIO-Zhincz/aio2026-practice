"""Tests for chunk_text + PROMPT (the parts that need no model). Run: pytest -q"""

from rag_core import PROMPT, chunk_text


def test_merges_short_paragraphs():
    text = "\n".join(f"dong {i}" for i in range(10))
    chunks = chunk_text(text, size=30, overlap=5)
    assert len(chunks) >= 2
    assert all(c.strip() for c in chunks)  # no empty chunks


def test_empty_text_gives_no_chunks():
    assert chunk_text("   \n  \n  ") == []


def test_short_text_is_one_chunk():
    assert chunk_text("hello world", size=1000) == ["hello world"]


def test_overlap_carries_previous_chunk_tail():
    text = "AAAAA\nBBBBB\nCCCCC"
    chunks = chunk_text(text, size=8, overlap=4)
    assert len(chunks) >= 2
    # the next chunk carries the tail of the previous one (overlap),
    # it doesn't start clean at "BBBBB"
    assert "AAA" in chunks[1]


def test_prompt_has_context_and_question_slots():
    p = PROMPT.format(context="YOLO is an object detection model", question="What is YOLO?")
    assert "YOLO is an object detection model" in p
    assert "What is YOLO?" in p
    assert "Don't make things up" in p  # the anti-hallucination line must stay
