# Day 05 — Demo next-token prediction (n-gram)

A lecture on LLMs (Pre-training GPT). To illustrate the core idea — **a language model = guessing the next token with the conditional probability `P(token | context)`** — I built a frequency-counting n-gram model in plain Python (no neural network, no external libraries).

## File
- `ngram_lm.py` — `tokenize`, `build_model`, `next_token_probs`, `predict_next`, `generate`. Runs on its own: `python ngram_lm.py`.
- `test_day05.py` — tests for the functions.

## The idea
Count over a text: for each context (the previous n-1 words), which words tend to follow and how many times. The probability of the next word = (the number of times that word followed) / (the total number of times the context appeared) → exactly the spirit of `P(xₙ | x₁…xₙ₋₁)` from the lesson. The only difference is that a real LLM learns it with a neural network instead of counting.

```python
from ngram_lm import build_model, tokenize, predict_next

model = build_model(
    tokenize("little by little a little becomes a lot . little by little a little becomes a lot"),
    n=4,
)
predict_next(model, ["little", "by", "little"])  # -> "a"
```

## Run it
```bash
pip install -r requirements.txt
python ngram_lm.py     # xem demo
pytest -q              # run the tests
```

## Limits (to see why we need a real LLM)
- An unfamiliar context (one that never appeared exactly like this) → it gives up and returns `None`. An LLM learns by *meaning*, so it generalises better.
- It only remembers exactly `n-1` words; a larger `n` needs much more data to get enough statistics.
