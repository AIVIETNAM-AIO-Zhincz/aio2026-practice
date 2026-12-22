"""
AIO2026 M01W04 - NLP Streamlit text preprocessing app — 24/06/2026

Run:  streamlit run preprocessing_app.py
Reuses the pure pipeline in preprocess.py, with English stopwords from nltk.
"""

import nltk
import streamlit as st
from nltk.corpus import stopwords
from preprocess import preprocess


@st.cache_resource
def load_stopwords() -> frozenset[str]:
    """Load nltk's English stopword list (once, then cached)."""
    nltk.download("stopwords", quiet=True)
    return frozenset(stopwords.words("english"))


def main() -> None:
    """UI: enter text -> clean it -> show the tokens."""
    st.title("Text preprocessing (NLP)")

    sw = load_stopwords()
    raw = st.text_area("Paste some text (or pipe it in from the web scraping step):")

    if st.button("Clean") and raw.strip():
        tokens = preprocess(raw, sw)
        st.subheader("Clean tokens")
        st.write(tokens)
        st.metric("Token count", len(tokens))


if __name__ == "__main__":
    main()
