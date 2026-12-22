# aio2026-practice

Practice repo for the **AI Việt Nam — AIO 2026** course (Basic Python for AI and Data Science) — **practice code, organised by AI branch**. Theory notes are kept in an Obsidian vault.

> 📦 The **AIO Conquer 2026 project** (Budget Planner + Agent OS specs) has **moved to its own repo**: [`aio-conquer-2026`](https://github.com/AIVIETNAM-AIO-Zhincz/aio-conquer-2026), with its git history intact. This repo now only holds **learning code by AI branch** + `aiolib` + the shared `agent-os/standards`.

## Way of working — Spec-Driven Development (Agent OS)

A minimal toolset: **Agent OS (the frame) + Claude Code (the engine) + Git/GitFlow + TDD discipline**.

| Component | Role | Type |
|---|---|---|
| **Agent OS** | Standards + spec workflow (the director); slash commands for Claude Code | Tool (install with `~/agent-os/scripts/project-install.sh`) |
| **Claude Code** | The agent that writes and edits code (the actor) | Tool |
| **Git / GitFlow** | Current branch = feature context; isolation and traceability | Tool (see `BRANCHING.md`) |
| **TDD** | Tests prove the spec is right — write the test first, implement after | **Discipline**, not software |
| **`CLAUDE.md`** | Lasting context: build/test commands, environment conventions | File |

**Principle:** Standards + Spec say *what* must be true → Tests *prove* it → Claude Code *implements*. Always create the **write-the-test task first**, then the implementation task.

**Scope:** spec-driven Agent OS is for **projects with clear specs**, which now live in [`aio-conquer-2026`](https://github.com/AIVIETNAM-AIO-Zhincz/aio-conquer-2026). This repo only keeps **`agent-os/standards/`** (shared code conventions); practice code by AI branch can be written freely, no spec needed.

**Agent OS (v3.0):**
- `agent-os/standards/` — the project's coding standards (committed, shared by the whole team).
- `.claude/commands/agent-os/` — slash commands for Claude Code (`.claude/` is **gitignored**; everyone runs `project-install.sh` themselves).
- Main commands: `/discover-standards` (pull patterns from the codebase) · `/inject-standards` · `/plan-product` · `/shape-spec`.

> Reinstall on another machine: `cd ~ && git clone https://github.com/buildermethods/agent-os.git && rm -rf ~/agent-os/.git`, then run `~/agent-os/scripts/project-install.sh` inside the repo.

## Structure

```
aiolib/                   # Practice function library (with tests) — activations (sigmoid, tanh, ReLU family, ELU, SELU, GELU, SiLU, softplus, softmax), metrics, trig
tests/                    # Pytest tests for aiolib (TDD)
python-basics/            # Python fundamentals
│   ├── branching/           # variables, functions, if-elif-else, ReLU, rule-based chatbot
│   ├── string-loops/        # for/while, estimating Pi/e, Newton sqrt
│   ├── basic-sql/           # CREATE/INSERT/SELECT/WHERE/JOIN (PostgreSQL)
│   └── streamlit-apps/      # factorial, power, student-score apps
data-science/             # Data and analysis
│   └── tabular-timeseries/  # Pandas, time-series
computer-vision/          # Computer vision
│   └── lsvit-hmdb51/        # LS-ViT video action recognition on HMDB51 (hint notebook with TODOs)
machine-learning/         # Machine learning
│   ├── decision_tree.ipynb
│   ├── activation-functions/        # sigmoid, tanh, ReLU, ELU, GELU, softmax... + plots
│   ├── multi-label-classification/  # Binary Relevance, C2AE
│   └── continual-learning/          # Split MNIST
nlp-llm/                  # NLP & LLM
│   ├── text-preprocessing/  # web scraping + NLP preprocessing pipeline + Streamlit app
│   └── keep-track/          # day03 vector search + RAG, day04 chatbot RAG, day05 n-gram LM
agent-os/standards/       # Shared coding standards (Agent OS)
slides/                   # Lesson slides (gitignored — only the README is kept)
.github/workflows/ci.yml  # CI: lint + format check + test
```

> The Conquer project (Budget Planner, 40 specs) moved to [`aio-conquer-2026`](https://github.com/AIVIETNAM-AIO-Zhincz/aio-conquer-2026).

## Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt          # libraries for running the notebooks
pip install -r requirements-dev.txt      # dev tools (ruff, pytest, pre-commit)
pre-commit install                       # turn on the hook that blocks bad commits
```

The runtime is pinned in `.python-version` (Python 3.10).

## Code quality and CI

The same checks run **locally and in CI** (so "the lint passes on my machine" can't happen):

```bash
ruff check .          # lint
ruff format .         # format (Black-compatible, line-length 100)
pytest                # run tests
```

- **Pre-commit** (`.pre-commit-config.yaml`): lints/formats and cleans whitespace/EOF on commit.
- **GitHub Actions** (`.github/workflows/ci.yml`): on push/PR to `production`/`develop` → `ruff check` → `ruff format --check` → `pytest`.
- **TDD:** write tests first in `tests/` (`test_*.py`), implement in `aiolib/` afterwards.

> Repo setup checklist: see the note `DevProd 5 - Repo Setup Checklist` in the Obsidian vault.

## Module 1 progress (following the course schedule)

- [x] W01 — Reading & StudyGuide, Tabular/Time-series, Basic Python, SQL, String & Loops
- [ ] W02 — Image/Video · List · SQL Retrieval · Dictionary/Histogram · Coding Methodology
- [ ] W03 — Text/Audio · OOP · SQL Cleaning · Graph/Tree · Git/GitHub
- [ ] W04 — Project 1.1 (Streamlit) · Project 1.2 (AI-assisted DS) · Exam (28/06)
- [ ] W05 — GitHub Submission · Blog/Report · Conquer Presentation (05/07)
