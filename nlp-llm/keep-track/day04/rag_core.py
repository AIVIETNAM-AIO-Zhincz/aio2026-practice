"""The RAG core for Project 1.2 — split out so the Streamlit app and the tests can share it.

Follows the tutorial: pypdf reads the PDF, chromadb is the vector store, ollama handles
embedding + the LLM.
chunk_text is kept separate because it is pure text and needs no model -> it can be tested directly.
"""

import pypdf

LLM_MODEL = "vicuna:7b-v1.5-q5_1"
EMBED_MODEL = "bge-m3"

PROMPT = """You are a Q&A assistant. Use the context passages below to answer the question.
If the context doesn't have the information, say you don't know. Don't make things up.
Keep the answer short and accurate, in English.

Context:
{context}

Question: {question}

Answer:"""


def read_pdf(path):
    reader = pypdf.PdfReader(path)
    # `or ""` so a page with only images (no text) doesn't raise an error
    return "\n".join(p.extract_text() or "" for p in reader.pages)


def chunk_text(text, size=1000, overlap=200):
    paras = [p.strip() for p in text.split("\n") if p.strip()]
    chunks, cur = [], ""
    for p in paras:
        if len(cur) + len(p) + 1 <= size:
            cur += p + "\n"
        else:
            if cur:
                chunks.append(cur.strip())
            # keep the last 200 characters of the previous chunk as the join,
            # so sentences aren't cut off
            cur = (cur[-overlap:] + p + "\n") if overlap else (p + "\n")
    if cur.strip():
        chunks.append(cur.strip())
    return chunks


def embed(texts):
    import ollama

    return ollama.embed(model=EMBED_MODEL, input=texts)["embeddings"]


def build_collection(chunks):
    import chromadb

    client = chromadb.Client()
    col = client.get_or_create_collection("rag")
    col.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=chunks,
        embeddings=embed(chunks),
    )
    return col


def retrieve(col, query, k=4):
    res = col.query(query_embeddings=embed([query]), n_results=k)
    return res["documents"][0]


def rag(col, question, k=4):
    import ollama

    context = "\n\n".join(retrieve(col, question, k))
    resp = ollama.chat(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": PROMPT.format(context=context, question=question)}],
        options={"temperature": 0},
    )
    return resp["message"]["content"]


if __name__ == "__main__":
    chunks = chunk_text(read_pdf("./YOLOv10_Tutorials.pdf"))
    print("Number of chunks:", len(chunks))
    col = build_collection(chunks)
    print(rag(col, "What is YOLOv10?"))
