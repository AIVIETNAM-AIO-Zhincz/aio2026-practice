# CLAUDE.md

Guidance for Claude Code when working in this repo.

## Project

Practice repo for the **AI Việt Nam — AIO 2026** course (Basic Python for AI and Data Science). It holds the **practice code from each lesson**.

Theory notes live in an Obsidian vault (outside the repo).

> The **AIO Conquer 2026** project (Budget Planner + Agent OS specs) moved to its own repo: `aio-conquer-2026` (https://github.com/AIVIETNAM-AIO-Zhincz/aio-conquer-2026).

## Structure

```
python-basics/           # branching, string-loops, basic-sql, streamlit-apps  (.py + .ipynb)
data-science/            # tabular-timeseries (pandas)
computer-vision/         # lsvit-hmdb51 (video action recognition)
machine-learning/        # decision_tree, multi-label-classification
nlp-llm/                 # text-preprocessing, keep-track: vector search, RAG, chatbot, n-gram
agent-os/standards/      # shared coding standards (Agent OS)
```

Organised by **AI branch** (not by module or week). Put new code in `{branch}/{topic}/`; create a new branch folder when needed.

## Git workflow — GitFlow (REQUIRED)

See `BRANCHING.md`. In short:

- `production` — the stable branch (default); takes only releases/hotfixes, tagged `vX.Y.Z`.
- `develop` — the integration branch; **day-to-day work happens here**.
- `feature/*` (from `develop`) · `release/*` (from `develop`) · `hotfix/*` (from `production`).

**Do NOT commit straight to `production`.** New feature → create `feature/*` from `develop`. Commit/push only when the user asks.

## Conventions

- Python: write clear code, short English docstrings for functions; prefer runnable examples that print the expected result in a comment.
- `.ipynb` notebooks: Colab-friendly (use preinstalled libraries; show SQL with `sqlite3` and note the PostgreSQL differences).
- `.gitignore` already excludes heavy data (`*.csv`, `*.parquet`, `data/`, `models/`) — don't commit large data.

## Environment

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Coding Standards

Defined once and followed by the agent for every spec and piece of code (the Agent OS "standards layer" — see `agent-os/standards/`).

**Python**
- Follow **PEP 8**; 4-space indent; lines up to ~100 characters.
- Naming: `snake_case` for functions/variables, `PascalCase` for classes, `UPPER_SNAKE` for constants.
- **Type hints** on parameters and return values of public functions.
- Short English **docstring** for every function/class (purpose, input/output).
- Prefer pure functions that are easy to test; avoid hidden side effects.
- Use `if __name__ == "__main__":` for demos; don't run code at module level.

**Structure and libraries**
- One folder per topic: `{ai-branch}/{topic}/`.
- Base libraries: NumPy, Pandas (Polars/DuckDB when performance matters). Don't add a new dependency until it's needed (YAGNI).
- Don't commit heavy data (`.gitignore` is already set up).

**Test (TDD)**
- Put tests next to the code or in `tests/`, name them `test_*.py`, run with `pytest`.
- Write tests **first**; every function gets at least one normal case and one edge case.

**Notebook**
- Colab-friendly: use preinstalled libraries; show SQL with `sqlite3` and note the PostgreSQL differences.
- A short markdown cell before each block of code; print the expected result in a comment.

> Detailed standards are managed with **Agent OS** in `agent-os/standards/` (run `/discover-standards` to pull patterns out of the codebase, `/inject-standards` to load them into context).

## Commit message

Short English messages following Conventional Commits where it makes sense (`feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`).

## Agent OS

The repo uses **Agent OS v3.0** (replacing Spec Kit) for spec-driven development:
- `agent-os/standards/` — coding standards (committed, shared by the team).
- `.claude/commands/agent-os/` — slash commands for Claude Code (`.claude/` is gitignored; run `~/agent-os/scripts/project-install.sh` to reinstall).
- Commands: `/discover-standards` · `/inject-standards` · `/index-standards` · `/plan-product` · `/shape-spec`.
