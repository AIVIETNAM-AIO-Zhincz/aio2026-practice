# Branching Strategy — GitFlow

This repo follows **GitFlow** (Vincent Driessen, 2010), with one change: the stable branch is called `production` instead of `main`/`master`.

## Long-lived branches

| Branch | Role |
|---|---|
| `production` | Released, stable code. Every release gets a `tag` (e.g. `v0.1.0`). **Default branch.** |
| `develop` | Integration branch — collects everything for the next version. **Day-to-day work happens here.** |

## Supporting branches (temporary — create when needed, delete after merging)

| Branch | Created from | Merged into | Purpose |
|---|---|---|---|
| `feature/*` | `develop` | `develop` | Build one feature (e.g. `feature/sample-task`) |
| `release/*` | `develop` | `production` + `develop` | Final polish before a release (e.g. `release/0.1.0`) |
| `hotfix/*` | `production` | `production` + `develop` | Urgent fix on a released version (e.g. `hotfix/sample-fix`) |

> The `feature/sample-task`, `release/0.1.0` and `hotfix/sample-fix` branches are just **examples**. In real work, create them when needed and delete them after merging.

## Example workflow

```bash
# New feature
git switch develop
git switch -c feature/payment
# ... code, commit ...
git switch develop && git merge feature/payment
git branch -d feature/payment

# Release
git switch -c release/1.0.0 develop
# ... tests, small fixes ...
git switch production && git merge release/1.0.0
git tag -a v1.0.0 -m "Release 1.0.0"
git switch develop && git merge release/1.0.0

# Urgent fix
git switch -c hotfix/1.0.1 production
# ... fix ...
git switch production && git merge hotfix/1.0.1 && git tag -a v1.0.1 -m "Hotfix 1.0.1"
git switch develop && git merge hotfix/1.0.1
```

## Feature codes and ticket tracing (REQUIRED)

Every `feature/*` branch must follow a **feature ticket** with a clear code, and every commit must show which ticket it belongs to, so code can be **traced back** to features.

### Feature codes

Follow the module structure of the repo:

| Kind of work | Code format | Example |
|---|---|---|
| Lessons (`M{NN}-.../W{NN}/`) | `M{NN}-W{NN}[-{topic}]` | `M01-W01-branching`, `M01-W01-sql` |
| Shared library (`aiolib/`) | `LIB-{topic}` | `LIB-metrics`, `LIB-activations` |

> The **Conquer** project moved to its own repo, [`aio-conquer-2026`](https://github.com/AIVIETNAM-AIO-Zhincz/aio-conquer-2026) (the `CQR-*` codes are used there).

### Naming feature branches

```
feature/{CODE}-{short-slug}
```

- `feature/M01-W01-branching` · `feature/M01-W01-newton-sqrt` · `feature/LIB-metrics`
- One branch = one ticket. Don't mix several codes in one `feature/*`.

### Commits must reference the code

Pick **one** of the two styles and stick with it within a branch:

- **Scope** (preferred): put the code in the Conventional Commits scope
  - `feat(M01-W01): add ReLU and edge-case tests`
  - `fix(CQR-ingestion): handle empty CSV files`
- **Footer** (when the scope doesn't fit the code): add a `Refs: {CODE}` line at the end of the commit
  - ```
    docs: add PostgreSQL notes to the SQL notebook

    Refs: M01-W01-sql
    ```

Each commit must trace back to **exactly one** ticket. Don't mix several features in one commit.

### Khi merge feature → develop

```bash
git switch develop
git merge --no-ff feature/M01-W01-branching -m "feat(M01-W01): branching, ReLU, chatbot

Refs: M01-W01-branching"
git branch -d feature/M01-W01-branching
```

Merge commits must also name the code (scope or `Refs:`) so each integration point traces back to a ticket.

## Merge and release message conventions

General rules:

- Always merge with `--no-ff` so the **merge commit** stays as a historical marker for each integration or release.
- Keep the **subject** short, in English, following Conventional Commits. The **body** lists notable changes, changelog-style.
- Releases must state the **version `vX.Y.Z`** following SemVer.
- Don't add `Co-Authored-By` to commit or merge messages.

### 1) `develop` → `release/X.Y.Z` (cut the branch and polish)

Create `release/X.Y.Z` from `develop`. After that it takes **only** `fix:`/`docs:`/`chore:` to stabilise — **no** new `feat:`.

```
chore(release): prepare vX.Y.Z

- Collect the features for vX.Y.Z from develop
- Bump the version, update the CHANGELOG
- Only bugfixes and polish on this branch
```

### 2) `release/X.Y.Z` → `production` (the official release)

```bash
git switch production
git merge --no-ff release/X.Y.Z -m "release: vX.Y.Z

Highlights:
- <highlight 1>
- <change 2>

Refs: release/X.Y.Z"

git tag -a vX.Y.Z -m "Release vX.Y.Z — <one-line summary>"
```

Then **back-merge into `develop`** to keep it in sync (version bump, fixes made during the release):

```bash
git switch develop
git merge --no-ff release/X.Y.Z -m "chore: back-merge vX.Y.Z into develop"
git branch -d release/X.Y.Z
```

### Subject cheat sheet

| Merge | Subject |
|---|---|
| `develop` → `release/*` | `chore(release): prepare vX.Y.Z` |
| `release/*` → `production` | `release: vX.Y.Z` + tag `vX.Y.Z` |
| back-merge → `develop` | `chore: back-merge vX.Y.Z into develop` |
| `hotfix/*` → `production` | `fix: vX.Y.Z <description>` + tag `vX.Y.Z` |

Theory notes: see `AIO2026M01SK02 - Git Branching Strategy` in the Obsidian vault.
