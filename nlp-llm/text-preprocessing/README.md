# Text preprocessing (M01 W04, Day 01)

NLP exercises from the 24/06/2026 session (Project 1.1).

| File | Exercise | Run |
|---|---|---|
| `text_collection.py` | Web scraping (requests + BeautifulSoup, dantri) | `python text_collection.py` |
| `preprocess.py` | Pure preprocessing pipeline (NFC -> lower -> strip punctuation -> tokenize -> drop stopwords) | `python preprocess.py` |
| `preprocessing_app.py` | Streamlit app that uses the pipeline | `streamlit run preprocessing_app.py` |
| `test_preprocess.py` | Tests for the pipeline | `pytest` |

```bash
pip install -r requirements.txt
```
