# Coding Style (Python)

- Follow **PEP 8**; 4-space indent; lines ≤ ~100 characters.
- Format with **`black`**, lint with **`ruff`** (run before committing).
- **Type hints** on parameters and return values of public functions.
- Short English **docstring** for every function/class (purpose, input/output).
- Prefer **pure functions** that are easy to test; avoid hidden side effects.
- Use `if __name__ == "__main__":` for demos; don't run code at module level.
- Don't add a new dependency until it's needed (YAGNI).
