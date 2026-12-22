"""A next-token prediction demo with a frequency-counting n-gram model (Day 05).

It illustrates the main idea of the lesson: a language model = guessing the next token from the
preceding context, through the conditional probability P(token | the previous few words).
No neural network,
just counting frequencies in plain Python, which shows the essence clearly.
"""

from collections import Counter, defaultdict


def tokenize(text):
    # split on whitespace + lowercase, enough for a demo
    return text.lower().split()


def build_model(tokens, n=2):
    """For each context (the previous n-1 words), count the words that tend to follow.

    Return a dict: context (tuple) -> Counter of the next words.
    """
    if n < 2:
        raise ValueError("n must be >= 2 (at least 1 context word is needed).")
    model = defaultdict(Counter)
    for i in range(len(tokens) - n + 1):
        context = tuple(tokens[i : i + n - 1])
        nxt = tokens[i + n - 1]
        model[context][nxt] += 1
    return model


def next_token_probs(model, context):
    """A list of (token, probability) for the next word, sorted descending.
    Empty if the context was never seen."""
    counter = model.get(tuple(context))
    if not counter:
        return []
    total = sum(counter.values())
    return [(tok, c / total) for tok, c in counter.most_common()]


def predict_next(model, context):
    """The most probable next word. None if the context was never seen."""
    probs = next_token_probs(model, context)
    return probs[0][0] if probs else None


def generate(model, start, length=10):
    """Generate 'length' more words: guess the next word, append it to the context, repeat."""
    if not model:
        return list(start)
    ctx_len = len(next(iter(model)))  # number of context words = n-1
    out = list(start)
    for _ in range(length):
        nxt = predict_next(model, out[-ctx_len:])
        if nxt is None:  # unfamiliar context -> stop
            break
        out.append(nxt)
    return out


if __name__ == "__main__":
    corpus = (
        "little by little a little becomes a lot . slow and steady wins the race . "
        "little by little is a valuable lesson . "
        "i am learning about language models . i am learning about ai ."
    )
    model = build_model(tokenize(corpus), n=4)  # 3 context words

    ctx = ["little", "by", "little"]
    print("Context:", " ".join(ctx))
    print("Predicted next word:", predict_next(model, ctx))
    print("Candidate probabilities:", next_token_probs(model, ctx))
    print("Try generating:", " ".join(generate(model, ["i", "am", "learning"], length=4)))
