# Testing — TDD

- **Write the test first**, implement after (Test-Driven Development).
- Tests go in `tests/` or next to the code, named `test_*.py`, run with **`pytest`**.
- Every public function has ≥ 1 test for the **normal case** and one for an **edge case**.
- Tests must be independent of run order; use fixtures for shared setup.
- For APIs: test both the **happy path** and **permission errors** (e.g. a Viewer can't edit → 403).
- For AI: test the **fallback** when the model is unsure; don't hard-assert randomly generated output.
