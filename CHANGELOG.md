# Changelog

All notable changes to this project are recorded here.
Follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [SemVer](https://semver.org/).

## [Unreleased]

## [0.4.0] - 2026-06-27

### Added
- **KEEP TRACK (M01 W04)**: challenge code for Day 03–05 at `M01-python-basics/W04/keep-track/` — image similarity (OpenCV), a RAG simulation, a PDF Q&A RAG chatbot (pypdf + ChromaDB + Ollama), and an n-gram next-token prediction demo. Tests included.
- W01 D02: 3 notebook demo Tabular & Time-series (`M01-python-basics/W01/02_tabular_timeseries/`).
- `mypy` config (static type checking) in `pyproject.toml`, pre-commit and CI — enforces type hints for `aiolib/`.

### Changed
- **Split out the Conquer project** (Budget Planner + `agent-os/product` + `agent-os/specs`) into its own repo, [`aio-conquer-2026`](https://github.com/AIVIETNAM-AIO-Zhincz/aio-conquer-2026) (git history kept). This repo keeps the shared `agent-os/standards/`.
- Test coverage with `pytest-cov`: `term-missing` report, `--cov-fail-under=100` threshold (in the spirit of TDD-NON-NEGOTIABLE).
- `CHANGELOG.md` follows the Keep a Changelog format.
- Added type hints to the functions in `branching.py` and `loops.py` (same standard as `aiolib/`).

### Fixed
- `aiolib/activations.py`: typed the dispatch dict with `Callable`, so mypy catches calls with an unknown signature.

## [0.1.0] - 2026-06-05

### Added
- Repo init: M01 W01 (branching, loops, basic SQL) + the Conquer pipeline skeleton.
- `aiolib` library (activations, metrics, trig) with `pytest` tests.
- Quality tooling: ruff (lint + format), pre-commit, GitHub Actions CI.
- Process docs: constitution, `CLAUDE.md`, `BRANCHING.md` (GitFlow).

[Unreleased]: https://github.com/AIVIETNAM-AIO-Zhincz/aio2026-practice/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/AIVIETNAM-AIO-Zhincz/aio2026-practice/releases/tag/v0.1.0
