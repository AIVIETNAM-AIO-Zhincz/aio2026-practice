# Day 04 — Project 1.2: a RAG Chatbot for PDF Q&A

A chatbot that answers questions from the content of one PDF file, built by following the tutorial with `pypdf` + `chromadb` + `ollama` + `streamlit`.

Pipeline: `PDF → chunk → embedding → vector DB → retrieve → prompt → LLM → answer`

## File
- `rag_core.py` — the core functions: `read_pdf`, `chunk_text`, `embed`, `build_collection`, `retrieve`, `rag`. Runs on its own (`python rag_core.py`).
- `chatbot_app.py` — the Streamlit app (upload a PDF + ask questions + keep the history), reusing the functions in `rag_core`.
- `test_day04.py` — tests for `chunk_text` + `PROMPT` (the parts that need no model).

## Run it
```bash
pip install -r requirements.txt
# install Ollama (ollama.com), then:
ollama pull bge-m3
ollama pull vicuna:7b-v1.5-q5_1

pytest -q                       # tests (no Ollama needed)
streamlit run chatbot_app.py    # web app, open http://localhost:8501
```

## Settings you'll tweak often
- `size` (chunk_size, default 1000): too small lacks context, too large adds noise.
- `overlap` (200, ~20%): keeps context across the boundary between 2 chunks.
- `k` (4): the number of passages handed to the LLM.
- `temperature` (0): keeps answers stable, which suits Q&A.

## Common problems
- Total characters ≈ 0 → the PDF is a scanned image, you need OCR.
- The bot makes things up even though the context has the answer → tighten the "don't make things up" prompt, change the model, keep `temperature=0`.
- `ollama` connection error → `ollama serve` isn't running or the model wasn't pulled.
- Slow → the machine has no GPU; try a lighter model (`qwen2.5:3b`, `nomic-embed-text`).

## Upgrades
- `chromadb.PersistentClient(path="./chroma_db")` so you don't re-embed.
- Show sources: print the context chunks along with the answer.
- Hybrid Search: BM25 + cosine.
