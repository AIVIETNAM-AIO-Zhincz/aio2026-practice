# slides/

A **local copy** of all the slides / PDF material for the AIO2026 + AIO Conquer 2026 courses, kept in the repo for quick reference while coding.

> [!important]
> This whole folder is **gitignored** (`slides/**`) — only `README.md` is committed.
> Slides are **not** pushed to the remote (to keep the repo light and respect the course material's copyright). The full originals are on OneDrive and indexed in the Obsidian vault.

## Source and how to sync

Mirrored from `OneDrive/AIO2026/` (keeping the folder structure), taking only `.pdf` + `.txt`:

```bash
SRC="$HOME/Library/CloudStorage/OneDrive-Personal/AIO2026"
DST="$HOME/Documents/GitHub/aio2026-practice/slides"
rsync -a --include='*/' --include='*.pdf' --include='*.txt' --exclude='*' "$SRC/" "$DST/"
find "$DST" -type d -empty -delete   # clean up empty folders
```

Re-run the command above whenever you download new lesson slides to OneDrive and `slides/` updates itself.

## Current structure (local, not committed)

```
slides/
├── AIO Conquer 2026/Advisor Roles/   # 5 role slides (AIE Pipeline/Data/Model, Tech Leader, QA)
├── M01-SelfLearning-DSA/             # [slide-01..04] Big O, Brute Force, Recursion, D&C + DP
├── M01-Skills-for-Coders/            # 01 Git/GitHub, 02 Branching, 03 Agile, 04 Jira (+ link YouTube .txt)
├── M01W01/                           # Module 1 - Week 1 (by lesson D01..D07)
│   ├── 00 - Reading & StudyGuide/    # StudyGuide, Reading (Common Errors, Colab)
│   ├── D01 - Orientation/            # Website Guide
│   ├── D02 - Tabular & Time-series/  # Slide + Quiz (+Solution)
│   ├── D03 - Basic Python/           # Slide + Quiz + Reading
│   ├── D04 - Basic SQL/              # Slide + Quiz + Reading
│   ├── D05 - String and Loops/       # Slide + Quiz + Reading (FOR/WHILE)
│   ├── D06 - Teamwork Tools/         # Slide
│   └── D07 - TA-Exercise/            # Slide + Quiz + Description (Activation Functions)
├── M01W02/                           # Module 1 - Week 2
│   ├── 00 - Reading & StudyGuide/
│   └── D08 - Office Hours/
└── Methodology/                      # added from AIO2025 (clean code & ways of working)
```

> [!note]
> The folder holds **Slides + Quiz + Reading + StudyGuide** (a mirror of the whole PDF set, not just slides) so nothing is missed when you need to look something up.
