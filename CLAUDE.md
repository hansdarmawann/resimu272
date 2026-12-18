# CLAUDE.md

Offline simulation + EDA of consumer AI subscription usage-limit resets
(5-hour session window, 7-day weekly window) for calendar year 2027.
Scope, decisions and acceptance checks: RESEARCH_INSTRUCTIONS.md.

## Commands (PowerShell, project root)
- Sync env: `uv sync`
- Build + run notebooks: see "Notebook workflow" in README.md
- Lint: `uv run ruff check reset_sim notebooks`
- Format check: `uv run ruff format --check reset_sim notebooks`

## Rules
- Edit notebooks through their paired `.py` (jupytext percent) files.
- PEP 8 via ruff, line length 79. Imports only in the first code cell.
- `data/raw/` is immutable. Never edit any `.xlsx`.
- No calls to any AI provider from code.
- Notebook prose in English; cite with numbered endnotes (Chicago).
