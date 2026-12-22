"""Tests for chunk_text + PROMPT (the parts that need no model). Run: pytest -q"""

from rag_core import PROMPT, chunk_text


def test_gop_cac_doan_ngan():
    text = "\n".join(f"dong {i}" for i in range(10))
    chunks = chunk_text(text, size=30, overlap=5)
    assert len(chunks) >= 2
    assert all(c.strip() for c in chunks)  # no empty chunks


def test_text_rong_thi_khong_co_chunk():
    assert chunk_text("   \n  \n  ") == []


def test_doan_ngan_gon_1_chunk():
    assert chunk_text("hello world", size=1000) == ["hello world"]


def test_overlap_noi_phan_duoi_chunk_truoc():
    text = "AAAAA\nBBBBB\nCCCCC"
    chunks = chunk_text(text, size=8, overlap=4)
    assert len(chunks) >= 2
    # the next chunk carries the tail of the previous one (overlap),
    # it doesn't start clean at "BBBBB"
    assert "AAA" in chunks[1]


def test_prompt_co_cho_dien_context_va_cau_hoi():
    p = PROMPT.format(context="YOLO is an object detection model", question="What is YOLO?")
    assert "YOLO is an object detection model" in p
    assert "What is YOLO?" in p
    assert "Don't make things up" in p  # the anti-hallucination line must stay
