# 2027 Reset Simulations

Offline simulation and EDA of consumer AI subscription usage-limit resets
(5-hour session window, 7-day weekly window) in calendar year 2027, written
as an HBS-style case.

## Decision question

*How should an analyst who depends on consumer AI subscriptions plan their
2027 workload around usage-limit resets, and which timing tactics are
off-limits?*

## Data source

`data/raw/2027_reset_simulations.xlsx` (8,760 hourly rows). This is the only
copy in the project and is never edited. Notebook 1.0 rebuilds it in
pandas and reconciles it (52 `week_num` mismatches from floating-point
drift in the workbook).

## Notebook workflow

Run from the project root in PowerShell after every edit to a `.py` file.
Build notebook 1.0 first (it writes the CSV that 2.0 reads).

```powershell
uv sync
uv run python -m ipykernel install --user --name reset-sim --display-name "Python (reset-sim)"
$nbs = @("1.0-da-generate-reset-calendar", "2.0-da-reset-eda-hbs-case")
foreach ($nb in $nbs) {
    uv run jupytext --sync "notebooks/$nb.py"
    uv run ruff format "notebooks/$nb.ipynb"
    uv run ruff check --fix "notebooks/$nb.ipynb"
    uv run jupyter nbconvert --to notebook --execute --inplace `
        --ExecutePreprocessor.kernel_name=reset-sim "notebooks/$nb.ipynb"
    uv run jupytext --sync "notebooks/$nb.ipynb"
}
uv run ruff check reset_sim notebooks
uv run ruff format --check reset_sim notebooks
uv run jupyter nbconvert --to html `
    "notebooks/2.0-da-reset-eda-hbs-case.ipynb" --output-dir reports
```

## Folder tree

```
├── CLAUDE.md, README.md, RESEARCH_INSTRUCTIONS.md
├── pyproject.toml, uv.lock, .python-version, jupytext.toml
├── data/  external/ interim/ processed/ raw/
├── docs/
├── notebooks/  1.0-da-generate-reset-calendar.{py,ipynb}
│               2.0-da-reset-eda-hbs-case.{py,ipynb}   <- deliverable
├── references/sources.md
├── reports/    2.0-da-reset-eda-hbs-case.html, figures/
└── reset_sim/  __init__.py, config.py, plots.py
```

## Deviations from Cookiecutter Data Science v2

No `models/`, no `modeling/`, no `dataset.py`/`features.py` (data generation
lives in notebook 1.0), no `Makefile` (Windows; commands are above), no
`LICENSE` (left to the user).

## Outputs

- `data/processed/reset_calendar_2027.csv`
- `data/interim/xlsx_reconciliation.csv`
- `notebooks/2.0-da-reset-eda-hbs-case.ipynb` (deliverable) and its HTML
  export in `reports/`
- `reports/figures/exhibit_NN_*.png` (Exhibits 3, 4, 6, 8, 9, 10)
- `references/sources.md`

Not legal advice; written in the style of the HBS case method, not
affiliated with Harvard Business School.
