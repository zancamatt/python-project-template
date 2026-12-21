# <Project title>

<One-sentence summary of what this project does.>

## Problem
<What question or business problem does this address, and why does it matter?>

## Approach
<Data, method and key design choices. See [`docs/model_card.md`](docs/model_card.md) for details.>

## Results
<Key findings, metrics, charts. Be honest about limitations.>

## How to run
Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync                      # create .venv and install dependencies
uv run pytest                # run tests
uv run ruff check            # lint
uv run ruff format           # format
```

## Project structure
```
├── src/project_name/   # package code (all logic lives here)
├── tests/              # pytest tests
├── notebooks/          # exploration only; imports from src/
├── configs/            # parameters (YAML)
├── data/               # local data (git-ignored)
├── docs/               # model card and other documentation
└── pyproject.toml      # dependencies and tool configuration
```

## Author
<Name> · <LinkedIn / GitHub link>

---

<details>
<summary>Using this template (delete this section afterwards)</summary>

1. Copy the folder and rename it.
2. Rename `src/project_name/` to your package name.
3. Replace `project_name` in `pyproject.toml`, `tests/`, `src/` and `CLAUDE.md`
   (e.g. `grep -rl project_name . --exclude-dir=.venv`).
4. Delete `uv.lock` and `.venv/`, then run `uv sync`.
5. Fill in the placeholders marked `<...>`.
</details>
