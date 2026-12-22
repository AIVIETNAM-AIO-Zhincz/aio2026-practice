"""Simulate how RAG works (Day 03).

3 steps: Indexing (text -> vector) -> Retrieval (pick the closest passages with cosine)
-> Generation (put the context in the prompt so the LLM answers with a source).

Embedding uses sentence-transformers (a Vietnamese model), loaded when run for real.
"""

import numpy as np
from vector_metrics import cosine_similarity_scores


def chunk_text(text, chunk_size=50, overlap=10):
    """Cut the text into chunks of ~chunk_size WORDS, with `overlap` words shared between chunks."""
    words = text.split()
    if not words:
        return []
    step = chunk_size - overlap
    chunks = []
    for i in range(0, len(words), step):
        chunks.append(" ".join(words[i : i + chunk_size]))
        if i + chunk_size >= len(
            words
        ):  # once all the words are used, stop so we don't create an empty chunk
            break
    return chunks


def embed(texts, model=None):
    """Encode a list of texts into vectors. If no model is passed, load the Vietnamese sbert."""
    if model is None:
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer("keepitreal/vietnamese-sbert")
    return np.asarray(model.encode(texts))


def retrieve(query, documents, vector_db, model=None, top_k=1):
    """Return the top_k (document, cosine score) most relevant to the question."""
    q = embed([query], model)[0]
    scores = cosine_similarity_scores(q, vector_db)
    idx = np.argsort(scores)[::-1][: min(top_k, len(documents))]  # clamp top_k
    return [(documents[i], float(scores[i])) for i in idx]


def build_prompt(query, contexts):
    """Put the retrieved context into the prompt template, forcing an answer from that context."""
    ctx = "\n".join(f"- {c}" for c in contexts)
    return (
        "Use the context below to answer the question.\n"
        "Do not use outside information. If the context isn't enough, "
        "answer 'Not enough information'.\n\n"
        f"Context:\n{ctx}\n\nQuestion: {query}\nAnswer:"
    )


if __name__ == "__main__":
    documents = [
        "The AIO2026 course has 10 in-depth modules on Artificial Intelligence.",
        "A guide to the online enrolment procedure and tuition payment.",
        "A guide to data structures and algorithms with Python for working with arrays.",
    ]
    vector_db = embed(documents)
    query = "How many parts does the AIO2026 course have?"
    contexts = [doc for doc, _ in retrieve(query, documents, vector_db)]
    print(build_prompt(query, contexts))
