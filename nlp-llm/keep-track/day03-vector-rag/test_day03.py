"""Tests for the Day 03 code. Run: pytest -q

Covers the parts that need no model: metrics, chunk_text, build_prompt, image handling.
"""

import cv2
import numpy as np
from image_similarity import process_image, search_similar
from rag_simulation import build_prompt, chunk_text
from vector_metrics import cosine_similarity, cosine_similarity_scores, l1_distance, l2_distance


# ---------- metrics ----------
def test_l1_l2():
    assert l1_distance([0, 0], [3, 4]) == 7.0  # |0-3| + |0-4|
    assert l2_distance([0, 0], [3, 4]) == 5.0  # 3-4-5 triangle


def test_cosine():
    assert cosine_similarity([1, 0], [2, 0]) == 1.0  # same direction
    assert cosine_similarity([1, 0], [0, 5]) == 0.0  # perpendicular
    assert cosine_similarity([0, 0], [1, 2]) == 0.0  # zero vector -> 0, not nan


def test_cosine_scores_xep_hang():
    db = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
    scores = cosine_similarity_scores([1.0, 0.0], db)
    assert np.argmax(scores) == 0  # closest to row 0


# ---------- images ----------
def _write_image(path, value, size=(10, 10)):
    cv2.imwrite(str(path), np.full(size, value, dtype=np.uint8))


def test_process_image_normalizes(tmp_path):
    p = tmp_path / "white.png"
    _write_image(p, 255)
    vec = process_image(str(p), size=(8, 8))
    assert vec.shape == (64,)  # 8x8 flattened
    assert vec[0] == 1.0  # pixel 255 -> 1.0


def test_search_finds_closest_image(tmp_path):
    ds = tmp_path / "data"
    ds.mkdir()
    _write_image(ds / "black.png", 0)
    _write_image(ds / "gray.png", 128)
    _write_image(ds / "white.png", 255)
    query = tmp_path / "q.png"
    _write_image(query, 130)  # closest to gray (128)
    kq = search_similar(str(query), str(ds), size=(8, 8), metric="l2", top_k=1)
    assert kq[0][0] == "gray.png"


# ---------- rag ----------
def test_chunk_text():
    text = " ".join(str(i) for i in range(10))  # "0 1 2 ... 9"
    chunks = chunk_text(text, chunk_size=4, overlap=1)
    assert chunks[0] == "0 1 2 3"
    assert chunks[1].startswith("3")  # overlaps by 1 word
    assert chunk_text("") == []


def test_build_prompt():
    p = build_prompt("What does AIO2026 cover?", ["The AIO2026 course has 10 modules."])
    assert "Context:" in p and "Question:" in p
    assert "The AIO2026 course has 10 modules." in p
