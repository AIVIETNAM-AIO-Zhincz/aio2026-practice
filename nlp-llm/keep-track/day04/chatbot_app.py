"""A Streamlit interface for the PDF Q&A RAG Chatbot.

Reuses chunk_text / embed / PROMPT from rag_core. Run:
    streamlit run chatbot_app.py     (make sure ollama is already running)
"""

import os
import tempfile
import time

import chromadb
import ollama
import pypdf
import streamlit as st
from rag_core import LLM_MODEL, PROMPT, chunk_text, embed

# Streamlit reruns the whole file on every interaction -> keep state so it isn't lost
for key, val in {"collection": None, "pdf_name": "", "chat_history": []}.items():
    st.session_state.setdefault(key, val)


def process_pdf(uploaded_file):
    # the uploaded file lives in RAM and pypdf needs a real file,
    # so write it to disk temporarily and delete it afterwards
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.getvalue())
        path = tmp.name
    text = "\n".join(p.extract_text() or "" for p in pypdf.PdfReader(path).pages)
    os.unlink(path)

    chunks = chunk_text(text)
    # name the collection with a timestamp so it doesn't collide when the file changes
    col = chromadb.Client().get_or_create_collection(f"rag_{int(time.time())}")
    col.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=chunks,
        embeddings=embed(chunks),
    )
    return col, len(chunks)


def rag(question, collection, k=4):
    res = collection.query(query_embeddings=embed([question]), n_results=k)
    context = "\n\n".join(res["documents"][0])
    resp = ollama.chat(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": PROMPT.format(context=context, question=question)}],
        options={"temperature": 0},
    )
    return resp["message"]["content"]


st.set_page_config(page_title="PDF RAG Chatbot", layout="wide", initial_sidebar_state="expanded")
st.title("PDF RAG Assistant: Native")

with st.sidebar:
    st.subheader("Upload a document")
    f = st.file_uploader("Choose a PDF file", type="pdf")
    if f and st.button("Process PDF", use_container_width=True):
        with st.spinner("Processing..."):
            st.session_state.collection, n = process_pdf(f)
            st.session_state.pdf_name = f.name
            st.session_state.chat_history = []
        st.success(f"{n} chunks")
    st.info(st.session_state.pdf_name if st.session_state.pdf_name else "No document yet")
    if st.button("Clear chat history", use_container_width=True):
        st.session_state.chat_history = []

for m in st.session_state.chat_history:
    with st.chat_message(m["role"]):
        st.write(m["content"])

if st.session_state.collection is None:
    st.info("Upload and process a PDF before chatting.")
    st.chat_input("Type a question...", disabled=True)
else:
    q = st.chat_input("Type your question...")
    if q:
        st.session_state.chat_history.append({"role": "user", "content": q})
        with st.chat_message("user"):
            st.write(q)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                ans = rag(q, st.session_state.collection)
            st.write(ans)
        st.session_state.chat_history.append({"role": "assistant", "content": ans})
