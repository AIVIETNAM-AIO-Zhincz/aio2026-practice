"""
AIO2026 M01W04 - NLP text preprocessing pipeline — 24/06/2026

Pure functions for the classic pipeline:
    Unicode normalisation -> lowercasing -> punctuation removal -> tokenize -> stopword removal.
The logic is kept separate so it is easy to test (see test_preprocess.py); the UI lives in
preprocessing_app.py.
"""

import re
import string
import unicodedata

# A tiny set of English stopwords for the demo; in practice use nltk.corpus.stopwords.
DEFAULT_STOPWORDS: frozenset[str] = frozenset(
    {"the", "a", "an", "is", "are", "to", "of", "and", "in", "it"}
)


def normalize_unicode(text: str) -> str:
    """Normalise Unicode to NFC (merges look-alike NFC/NFD forms into one)."""
    return unicodedata.normalize("NFC", text)


def to_lowercase(text: str) -> str:
    """Lowercase everything (case folding)."""
    return text.lower()


def remove_punctuation(text: str) -> str:
    """Remove ASCII punctuation and collapse extra whitespace."""
    text = text.translate(str.maketrans("", "", string.punctuation))
    return re.sub(r"\s+", " ", text).strip()


def tokenize(text: str) -> list[str]:
    """Split text into tokens on whitespace (simple, no nltk needed)."""
    return text.split()


def remove_stopwords(tokens: list[str], stopwords: frozenset[str]) -> list[str]:
    """Drop the tokens that are in the stopword set."""
    return [t for t in tokens if t not in stopwords]


def preprocess(text: str, stopwords: frozenset[str] = DEFAULT_STOPWORDS) -> list[str]:
    """Run the full preprocessing pipeline and return the clean token list."""
    text = normalize_unicode(text)
    text = to_lowercase(text)
    text = remove_punctuation(text)
    tokens = tokenize(text)
    return remove_stopwords(tokens, stopwords)


if __name__ == "__main__":
    raw = "The cats are RUNNING quickly!!! :)"
    print(preprocess(raw))  # ['cats', 'running', 'quickly']
