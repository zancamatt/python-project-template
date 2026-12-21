# CLAUDE.md: <Project title>

## Goal
<What this project should achieve, and for whom. One short paragraph.>

## Structure
- `src/project_name/`: package code. All numerical and business logic lives here.
- `tests/`: pytest tests, one file per module (`test_<module>.py`).
- `notebooks/`: exploration only; must import from `src/`.
- `configs/`: YAML parameters; no hard-coded parameters in code.
- `data/`: local data, git-ignored. Never commit data.
- `docs/model_card.md`: keep updated when the model changes.

## Commands
```bash
uv sync                     # install / update environment
uv add <pkg>                # add a dependency (uv add --dev <pkg> for dev tools)
uv run pytest               # tests
uv run ruff check           # lint (add --fix to auto-fix)
uv run ruff format          # format
```

## Rules
- Run `ruff check`, `ruff format` and `pytest` before every commit.
- Work on a branch (`feat/...`, `fix/...`); never commit to `main`.
- Type hints and short docstrings on public functions.
- <Project-specific rules, e.g. "use log returns throughout", "dates in UTC">

## Current status
- **Done:** <...>
- **In progress:** <...>
- **Next:** <...>
- **Open questions:** <...>
