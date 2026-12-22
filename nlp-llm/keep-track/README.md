# KEEP TRACK — Module 01 (W04)

Code for the personal **KEEP TRACK** challenge (AIO2026 M01) — one exercise per day. Theory notes live in an Obsidian vault; this is the runnable code.

## day03 — Vector Database, RAG & finding similar images
- `vector_metrics.py` — L1 / L2 / cosine.
- `image_similarity.py` — image → vector → find the closest image (OpenCV).
- `rag_simulation.py` — a RAG simulation: chunk → embed → retrieve (cosine) → build the prompt.
- `test_day03.py` · `Data/` (sample images) · `AIO2026_M01_Day03_Colab.ipynb`.

## day04 — Project 1.2: a RAG chatbot for PDF Q&A
- `rag_core.py` — the core pipeline (pypdf + ChromaDB + Ollama).
- `chatbot_app.py` — a Streamlit app (upload a PDF + ask questions).
- `test_day04.py` · `README.md` · `AIO2026_M01_Day04_Colab.ipynb`.

## Run the tests
```bash
pip install -r day03/requirements.txt -r day04/requirements.txt
# -o addopts="" skips the aiolib coverage gate (configured in the root pyproject)
pytest day03/test_day03.py day04/test_day04.py -o addopts=""
```
