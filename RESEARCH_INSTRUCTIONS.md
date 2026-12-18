# Research Instructions: 2027 AI Usage-Limit Reset Simulation

> **Executor:** Claude Haiku or Sonnet, low–medium effort, running in Claude Code
> on Windows (PowerShell) from the project root
> `2027_reset_simulations/`.
> **Instruction author's verification date:** 2026-12-18.
> **Deliverable language:** English.

---

## 0. How to use this file (read first)

1. Read this whole file once before doing anything.
2. Execute **Phases 1 → 7 in order** (§15). Each phase ends with a check.
   Do not start the next phase until the check passes.
3. Every choice in §2 is **already decided**. Do not re-open it, do not
   offer alternatives, do not add tools or libraries that are not listed.
4. If a check fails: re-read the relevant section, fix, re-run. If it fails
   **twice**, stop and report the exact error output to the user. Never
   "fix" a check by changing the expected value.
5. Never invent a source, quote, URL, number, or date. Cite only what is in
   §13 or what you opened yourself.
6. Do not modify or delete the original file
   `2027_reset_simulations.xlsx` at the project root.
7. This project is **offline analysis only**. Do not send any request to
   ChatGPT, Gemini, Claude, or any AI provider API from code.

### Parameters (the user may edit these before you start)

| Parameter | Default | Used in |
|---|---|---|
| `AUTHOR_NAME` | `Data Analyst` | Notebook title block |
| `AUTHOR_INITIALS` | `da` | Notebook file names (CCDS convention) |
| `PROTAGONIST` | `Alex` (fictional, use they/them) | Case narrative |
| `SETTING` | "a mid-sized retail company in Jakarta" (fictional, no company name) | Case narrative |

If you change `AUTHOR_INITIALS`, replace `da` in **every** file name in this
document consistently.

---

## 1. Context and point of view

The researcher is a **data analyst who uses consumer AI subscription plans
to scale their own analysis work** (writing pandas, drafting narratives,
reviewing models). The plans have usage limits that run out mid-task, and
the analyst then has to wait for a reset. The analyst wants to understand
the **reset cadence** well enough to plan a full year of work, and wants to
know **which ways of timing resets are allowed** by the providers' terms.

The final notebook is written as a **business case in the style of the
Harvard Business School (HBS) case method**, with the analyst as the
protagonist.

---

## 2. Decisions already made (answers to the open questions in the brief)

### 2.1 Terminology: "AI Provider"?

- **AI provider** = the company: OpenAI, Google, Anthropic.
- **AI assistant** = the product: ChatGPT, Gemini app, Claude.
- **Consumer AI subscription plan** (or "paid tier") = ChatGPT Plus,
  Google AI Plus, Claude Pro.
- **Usage limit** = the capped amount of use per window. Anthropic and
  Google say "usage limits"; OpenAI's terms say "rate limits".
- **Reset** (Google says "refresh") = the moment a window's allowance is
  restored in full.

Use these terms consistently in the notebook. Write "consumer AI
subscription plans (ChatGPT Plus, Google AI Plus, Claude Pro)" on first use.

### 2.2 Research objective

**Primary:** Quantify how many usage-limit resets a single consumer AI
subscriber receives in calendar year 2027 under a 5-hour session window and
a 7-day weekly window: per year, per month, and per week. Then show how
that count changes with (a) the account's weekly reset day and (b) a
realistic workday usage pattern.

**Secondary:** Assess which reset-timing tactics are permitted under the
current consumer terms of OpenAI, Google, and Anthropic.

**Decision supported (HBS framing):** *How should an analyst who depends on
consumer AI subscriptions plan their 2027 workload around usage-limit
resets, and which timing tactics are off-limits?*

### 2.3 Research questions

| ID | Question |
|---|---|
| Q1 | How many resets (5-hour, weekly, combined) occur in 2027? |
| Q2 | Q1 broken down by month. |
| Q3 | Q1 broken down by week. |
| S1 | Sensitivity: how does the weekly reset day change the monthly count? |
| S2 | Scenario: continuous (24/7) use vs. a Mon–Fri 09:00–17:00 workday. |
| C1 | Compliance: is timing work around resets allowed under each provider's terms? |

**"Cumulative" in the brief = the `is_reset_period` column**, meaning hours
where at least one reset happens (the union of 5-hour and weekly resets).
Also show the arithmetic sum (5-hour + weekly), the overlap between them,
and a running cumulative total over the year (Exhibit 3), so that both
readings of "cumulative" are covered.

### 2.4 Assumptions: 5-hour window and 1-week window. Is this safe?

**Yes, as a model.** All three providers used a 5-hour + weekly structure
at the time of writing:

- Anthropic: "a session limit that resets every five hours, and weekly
  limits that reset once every week" [S1].
- Google (Gemini apps, including AI Plus): "Your limit refreshes every 5
  hours until you reach your weekly limit" [S5].
- OpenAI: 5-hour and weekly limits apply to Codex on ChatGPT Plus. The
  5-hour window was restored on 2026-08-25 after a temporary weekly-only
  period [S3, S4]. *Verify the current state; ChatGPT chat limits vary by
  model.*

**But state these caveats explicitly in the notebook:**

1. The xlsx places resets on a **fixed grid** starting 2027-01-01 00:00
   (every 5 h and every 168 h). In reality the 5-hour window **starts at
   your first message** [S1]. The grid is therefore the **theoretical
   maximum** under continuous back-to-back use, i.e. an upper bound.
2. The weekly reset time is **assigned per account** [S1]. The xlsx anchor
   (Friday 00:00, because 2027-01-01 is a Friday) is arbitrary, which is
   why S1 exists.
3. A reset count is **not** capacity. Allowance per window is not published
   in fixed units and depends on model, features, and context length [S5].
4. Providers changed these limits several times in 2025–2026. 2027 is a
   projection.
5. Time is treated as timezone-naive local time. This is exact for zones
   without daylight saving time (for example Asia/Jakarta, UTC+7).

### 2.5 Environment: conda, pip, or uv? Is Miniconda overkill?

**Use `uv`.** Miniconda **is overkill** here: every dependency (pandas,
numpy, matplotlib, seaborn, openpyxl, jupyter) ships as a pip wheel for
Windows, and there are no non-Python binary dependencies. That is the only
situation where conda earns its size and slower solver. Plain `pip + venv`
works but has no lockfile. `uv` gives a `pyproject.toml` + `uv.lock`
(reproducible), manages the Python version itself, and is fast [S12].

### 2.6 Heatmaps: yes. Statistical tests: no (overkill and inappropriate)

The data is **deterministic and complete**: every hour of 2027 is
enumerated, with no sampling and no randomness. Hypothesis tests and
p-values have no meaning here. Use:

- descriptive statistics (count, min, max, mean, std across months/weeks);
- **sensitivity and scenario analysis** (S1, S2) in place of inference.

State this reasoning in one short paragraph in the notebook's method note.

### 2.7 Code style

All code cells and `.py` files follow **PEP 8** [S10], enforced by **Ruff**
[S11] (Ruff lints and formats `.ipynb` by default from v0.6). Line length
**79**. Details in §6.

### 2.8 Folder structure

**Cookiecutter Data Science (CCDS) v2** layout [S9], created by hand (do not
run the interactive `ccds` CLI), plus the usual AI-project files
(`CLAUDE.md`, `README.md`). See §5.

### 2.9 Notebook format

Two notebooks (CCDS naming `<step>-<initials>-<description>`):

- `1.0-da-generate-reset-calendar`: technical: builds the data in pandas,
  reconciles with the xlsx.
- `2.0-da-reset-eda-hbs-case`: **the deliverable**: EDA written as an
  HBS-style case. See §9.

---

## 3. Source data: anatomy of the xlsx (already inspected)

File: `2027_reset_simulations.xlsx`, one sheet `Sheet1`, 8,760 data rows
(365 days × 24 h; 2027 is not a leap year), header in row 1.

| Col | Name | Excel formula (row 2 / row 3+) | pandas equivalent |
|---|---|---|---|
| A | `n` | `=SEQUENCE(365*24,,0)` | `np.arange(8760)` |
| B | `date_time` | B2 = `2027-01-01 00:00`; B3 = `B2+(1/24)` | `pd.date_range("2027-01-01", periods=8760, freq="h")` |
| C | `year` | `=TEXT($B2,"yyyy")` | `.dt.year` |
| D | `month` | `=TEXT($B2,"mmmm")` | `.dt.month_name()` |
| E | `name_of_day` | `=TEXT($B2,"dddd")` | `.dt.day_name()` |
| F | `week_num` | `=WEEKNUM($B2)` (return_type 1) | `excel_weeknum()` (below) |
| G | `is_weekly_reset` | `=INT(MOD(A2,168)=0)` | `(n % 168 == 0).astype(int)` |
| H | `is_hourly_reset` | `=INT(MOD(CEILING.MATH(24*(B2-$B$2)),5)=0)` | `(n % 5 == 0).astype(int)` |
| I | `is_reset_period` | `=INT(OR(G2:H2))` | `(G \| H).astype(int)` |

Notes:

- `is_hourly_reset` actually means **5-hour (session) reset**. Keep the
  column name for traceability, but label it "5-hour reset" in every
  exhibit.
- In pandas ≥ 2.2 the hourly alias is lowercase `"h"` (`"H"` is
  deprecated).
- Excel `WEEKNUM` return_type 1: weeks start on **Sunday**, and the week
  containing 1 January is week 1 [S13]. 2027 therefore has 53 weeks; week 1
  is only Fri 1 Jan–Sat 2 Jan (48 h) and week 53 is Sun 26 Dec–Fri 31 Dec.

```python
def excel_weeknum(ts: pd.Series) -> pd.Series:
    """Replicate Excel WEEKNUM(date) with the default return_type 1.

    Weeks start on Sunday; the week containing 1 January is week 1.
    """
    jan1 = pd.to_datetime(ts.dt.year.astype(str) + "-01-01")
    sunday_based_offset = (jan1.dt.dayofweek + 1) % 7
    return (ts.dt.dayofyear - 1 + sunday_based_offset) // 7 + 1
```

### 3.1 Known defect in the xlsx (report it as a finding)

Column B is built by repeatedly adding `1/24`, which accumulates binary
floating-point error (≈ 1.8 ms by year end) [S14]. Excel's `TEXT()` rounds,
so day and month names look correct, but `WEEKNUM()` truncates the serial
number. As a result **every Sunday 00:00 row (52 rows) carries the previous
week's number** in `week_num`. All reset flags (G, H, I) are correct because
they use integer `n` (and `CEILING` happens to absorb the drift).

The pandas version must use exact timestamps (`pd.date_range`), so it does
**not** reproduce this defect. Notebook 1.0 must document the 52 mismatches
in a reconciliation table.

### 3.2 Reference values (use as assertions; do not print them as "given")

| Check | Expected |
|---|---|
| Rows | 8,760 |
| First / last `date_time` | 2027-01-01 00:00 / 2027-12-31 23:00 |
| `is_hourly_reset` sum | 1,752 |
| `is_weekly_reset` sum | 53 |
| `is_reset_period` sum | 1,794 |
| Hours with both resets | 11 |
| February `is_hourly_reset` sum | 135 |
| xlsx vs pandas mismatches | 52, all in `week_num`, all Sunday 00:00 |
| Weekdays (Mon–Fri) in 2027 | 261 |

---

## 4. Environment setup (Phase 1)

Run from the project root in PowerShell.

1. Check uv: `uv --version`. If missing, **ask the user** before installing,
   then install with `winget install --id=astral-sh.uv -e` and open a new
   terminal. If winget is unavailable, use `python -m pip install --user uv`
   and replace `uv` with `python -m uv` in every command below.
2. Create the folders and files from §5 (`.gitkeep` in empty folders).
   README.md must exist before step 4: a one-line stub is fine now; write
   the full README in Phase 7.
3. Write `pyproject.toml` exactly as in §5.2, then pin Python:
   `uv python pin 3.12`
4. `uv sync` (downloads Python 3.12 if needed, creates `.venv` and
   `uv.lock`, installs `reset_sim` in editable mode).
5. Register the kernel:
   `uv run python -m ipykernel install --user --name reset-sim --display-name "Python (reset-sim)"`
6. Copy the data (do **not** move it):
   `Copy-Item 2027_reset_simulations.xlsx data/raw/`

**Check:** `uv run python -c "import pandas, seaborn, openpyxl, reset_sim; print('ok')"`
prints `ok`.

---

## 5. Project structure (CCDS v2, adapted)

```
2027_reset_simulations/
├── CLAUDE.md                     <- context for AI coding agents (§5.4)
├── README.md                     <- overview + how to reproduce (§5.5)
├── RESEARCH_INSTRUCTIONS.md      <- this file (do not edit while executing)
├── pyproject.toml                <- deps + ruff config (§5.2)
├── uv.lock                       <- generated by `uv sync`
├── .python-version               <- generated by `uv python pin 3.12`
├── jupytext.toml                 <- pairs .py <-> .ipynb (§6)
├── .gitignore
├── 2027_reset_simulations.xlsx   <- ORIGINAL; leave untouched
├── data/
│   ├── external/                 <- empty (.gitkeep)
│   ├── interim/                  <- xlsx_reconciliation.csv
│   ├── processed/                <- reset_calendar_2027.csv
│   └── raw/                      <- 2027_reset_simulations.xlsx (copy)
├── docs/                         <- empty (.gitkeep)
├── notebooks/
│   ├── 1.0-da-generate-reset-calendar.py      <- source (percent format)
│   ├── 1.0-da-generate-reset-calendar.ipynb   <- executed notebook
│   ├── 2.0-da-reset-eda-hbs-case.py
│   └── 2.0-da-reset-eda-hbs-case.ipynb        <- THE DELIVERABLE
├── references/
│   └── sources.md                <- source log (§12)
├── reports/
│   ├── 2.0-da-reset-eda-hbs-case.html
│   └── figures/                  <- exhibit_NN_<slug>.png
└── reset_sim/                    <- project package (CCDS "module")
    ├── __init__.py               <- one-line docstring only
    ├── config.py                 <- §5.3
    └── plots.py                  <- §5.3
```

Intentional deviations from CCDS (state them in README): no `models/`, no
`modeling/`, no `dataset.py`/`features.py` (data generation must live in
notebook 1.0 per the brief), no `Makefile` (Windows; commands are in
README), no `LICENSE` (user decides).

### 5.1 `.gitignore`

```
.venv/
__pycache__/
.ipynb_checkpoints/
.ruff_cache/
```

### 5.2 `pyproject.toml`

```toml
[project]
name = "reset-sim"
version = "0.1.0"
description = "Simulation and EDA of AI subscription usage-limit resets in 2027"
readme = "README.md"
requires-python = ">=3.12"
dependencies = [
    "pandas>=2.2",
    "numpy>=2.0",
    "matplotlib>=3.9",
    "seaborn>=0.13",
    "openpyxl>=3.1",
]

[dependency-groups]
dev = [
    "jupyterlab>=4.2",
    "ipykernel>=6.29",
    "nbconvert>=7.16",
    "jupytext>=1.16",
    "ruff>=0.6",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["reset_sim"]

[tool.ruff]
line-length = 79
target-version = "py312"
extend-exclude = ["notebooks/*.py"]

[tool.ruff.lint]
select = ["E", "W", "F", "I", "N", "B", "UP"]

[tool.ruff.lint.isort]
known-first-party = ["reset_sim"]
```

### 5.3 Package files (write exactly)

`reset_sim/config.py`

```python
"""Project paths and simulation constants."""

from pathlib import Path

PROJ_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJ_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
INTERIM_DATA_DIR = DATA_DIR / "interim"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
REPORTS_DIR = PROJ_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

RAW_XLSX = RAW_DATA_DIR / "2027_reset_simulations.xlsx"
RECONCILIATION_CSV = INTERIM_DATA_DIR / "xlsx_reconciliation.csv"
CALENDAR_CSV = PROCESSED_DATA_DIR / "reset_calendar_2027.csv"

YEAR = 2027
HOURS_IN_YEAR = 365 * 24  # 2027 is not a leap year.
SESSION_WINDOW_HOURS = 5
WEEKLY_WINDOW_HOURS = 7 * 24
WEEKLY_ANCHOR_OFFSET_HOURS = 0  # 0 = Fri 2027-01-01 00:00, as in the xlsx.

WORKDAY_SESSION_START_HOURS = (9, 14)  # Mon-Fri 09:00-17:00 scenario.
MONTH_ORDER = [
    "January", "February", "March", "April", "May", "June", "July",
    "August", "September", "October", "November", "December",
]
DAY_ORDER = [
    "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
    "Sunday",
]
```

(Run `uv run ruff format reset_sim` afterwards; it may reflow the lists.)

`reset_sim/plots.py`

```python
"""Exhibit helpers: consistent heatmaps and figure saving."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from reset_sim.config import FIGURES_DIR


def save_exhibit(fig: plt.Figure, exhibit_no: int, slug: str) -> None:
    """Save a figure as reports/figures/exhibit_NN_<slug>.png."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    path = FIGURES_DIR / f"exhibit_{exhibit_no:02d}_{slug}.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")


def plot_heatmap(
    table: pd.DataFrame,
    exhibit_no: int,
    title: str,
    slug: str,
    row_normalize: bool = False,
    figsize: tuple[float, float] = (12.0, 3.5),
) -> plt.Figure:
    """Draw an annotated count heatmap and save it as an exhibit.

    Args:
        table: Wide table of integer counts (index = rows,
            columns = columns). Name the index and columns; the names
            become axis labels.
        exhibit_no: Exhibit number used in the title and file name.
        title: Short exhibit title (no "Exhibit N" prefix).
        slug: Kebab-case file-name suffix.
        row_normalize: Colour each row by its own min-max range while
            keeping raw counts as labels. Use when rows have very
            different scales (e.g. 5-hour vs weekly resets).
        figsize: Figure size in inches.

    Returns:
        The Matplotlib figure.
    """
    counts = table.astype(int)
    colours = counts.astype(float)
    if row_normalize:
        row_min = colours.min(axis=1)
        row_span = (colours.max(axis=1) - row_min).replace(0, 1)
        colours = colours.sub(row_min, axis=0).div(row_span, axis=0)
    fig, ax = plt.subplots(figsize=figsize)
    sns.heatmap(
        colours,
        annot=counts.to_numpy(),
        fmt="d",
        cmap="Blues",
        linewidths=0.5,
        cbar=not row_normalize,
        cbar_kws=None if row_normalize else {"label": "Resets"},
        ax=ax,
    )
    ax.set_title(f"Exhibit {exhibit_no}: {title}", loc="left")
    ax.set_xlabel(counts.columns.name or "")
    ax.set_ylabel(counts.index.name or "")
    fig.tight_layout()
    save_exhibit(fig, exhibit_no, slug)
    return fig
```

If `row_normalize=True`, add the sentence "Colour is scaled within each
row; numbers are raw counts." to the exhibit's *Note:* line.

### 5.4 `CLAUDE.md` (write this content)

```markdown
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
```

### 5.5 `README.md` must contain

Title; the decision question from §2.2; data source (the xlsx); the
"Notebook workflow" commands from §6; the folder tree; the CCDS deviations;
the outputs list; the note "Not legal advice; written in the style of the
HBS case method, not affiliated with Harvard Business School."

---

## 6. Notebook authoring workflow and PEP 8 rules

Writing `.ipynb` JSON by hand is error-prone. Author each notebook as a
**jupytext percent-format `.py` file**, then build the `.ipynb`.

`jupytext.toml` (project root):

```toml
formats = "ipynb,py:percent"
```

Percent format example:

```python
# %% [markdown]
# # Heading
# Prose paragraph.

# %%
import pandas as pd
```

**Notebook workflow** (run after every edit to a `.py`; also copy into
README):

```powershell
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

Build notebook 1.0 alone first (it produces the CSV notebook 2.0 reads):
run the loop with `$nbs = @("1.0-da-generate-reset-calendar")`.

**PEP 8 rules for code cells** (Ruff enforces most; follow all):

- All imports in the **first code cell**, grouped stdlib / third-party /
  first-party (`reset_sim`), alphabetical. Include
  `from IPython.display import display`.
- `snake_case` variables and functions, `UPPER_CASE` constants,
  max 79 characters per line (wrap long strings with implicit
  concatenation inside parentheses).
- Functions get a docstring (PEP 257) and type hints.
- No wildcard imports, no unused variables, no `print` of DataFrames (use
  `display`).
- One logical step per cell; keep code cells short (≤ ~25 lines).

---

## 7. Notebook 1.0: `1.0-da-generate-reset-calendar` (Phase 2)

Purpose: generate the 2027 reset calendar in pandas (formula-equivalent to
the xlsx), reconcile against the xlsx, save the processed dataset.

Cell plan:

1. **[md]** Title "1.0 Generate the 2027 Reset Calendar", one-paragraph
   purpose, inputs (`data/raw/2027_reset_simulations.xlsx`), outputs
   (`data/processed/reset_calendar_2027.csv`,
   `data/interim/xlsx_reconciliation.csv`). Note it is the technical
   appendix to notebook 2.0.
2. **[code]** Imports: `numpy`, `pandas`, `display`, `reset_sim.config`.
3. **[md]** The Excel → pandas mapping table from §3 (copy it).
4. **[code]** Build `calendar` column by column in the xlsx column order
   (`n`, `date_time`, `year`, `month`, `name_of_day`, `week_num`,
   `is_weekly_reset`, `is_hourly_reset`, `is_reset_period`), with a short
   comment above each line quoting the Excel formula. Use the constants from
   `config` (`HOURS_IN_YEAR`, `WEEKLY_WINDOW_HOURS`,
   `SESSION_WINDOW_HOURS`, `WEEKLY_ANCHOR_OFFSET_HOURS`). Use integer `n`
   for the reset flags, never float arithmetic on dates.
5. **[code]** Define `excel_weeknum()` (from §3) and apply it.
6. **[code]** Add derived columns **after** the nine original ones:
   `month_num`, `day_of_week_num` (Mon = 0), `hour_of_day`, `date`.
7. **[md]** "Reconciliation with the Excel workbook": what is compared.
8. **[code]** Load the xlsx with `pd.read_excel(config.RAW_XLSX,
   engine="openpyxl")`; round `date_time` with `.dt.round("s")`; compare
   all nine columns after `.astype(str)` on both sides; build a long
   mismatch table (`n`, `date_time`, `column`, `xlsx_value`,
   `pandas_value`); `display` the first rows and a count per column; save
   to `config.RECONCILIATION_CSV`.
9. **[code]** `assert` every row of §3.2 (plus: every mismatch is in
   `week_num`, on a Sunday, at hour 0).
10. **[md]** Finding: explain the floating-point drift defect (§3.1) in
    3–5 sentences, citing [S13] and [S14] as numbered endnotes.
11. **[code]** Save `calendar` to `config.CALENDAR_CSV` (`index=False`,
    `date_time` as `YYYY-MM-DD HH:MM:SS`).
12. **[md]** Summary (3 bullets) + endnotes for this notebook.

**Check:** notebook executes top to bottom with no errors; both CSVs exist;
all asserts pass.

---

## 8. Visual specification (all exhibits)

- Heatmaps via `reset_sim.plots.plot_heatmap` (sequential `Blues`
  colormap, annotated integer counts). Other charts via matplotlib, saved
  with `save_exhibit`.
- Order months January→December and days Monday→Sunday (`MONTH_ORDER`,
  `DAY_ORDER`); never alphabetical.
- Name index and columns (for example `table.index.name = "Reset type"`,
  `table.columns.name = "Month"`) so axes are labelled.
- Row labels for reset types: `"5-hour reset"`, `"Weekly reset"`,
  `"Any reset (union)"`.
- Every exhibit has, in the markdown cell **directly below** it:
  `*Source: Casewriter's analysis of the simulated 2027 hourly calendar
  (notebook 1.0).*` and, when needed, a `*Note:*` line (assumptions,
  partial weeks, colour scaling).

---

## 9. Notebook 2.0: `2.0-da-reset-eda-hbs-case`, the deliverable (Phases 4–5)

### 9.1 HBS case conventions to follow

Based on public case-writing guidance [S15, S16]:

- **Opens on the protagonist facing a decision under time pressure**; the
  case body is a story told in the **past tense, third person**.
- Background only as far as the protagonist would know it.
- Clear descriptive sub-headings; data lives in **numbered Exhibits**
  ("Exhibit 1", "Exhibit 2" …) with a title above and a *Source:* line
  below.
- The case body **ends at the decision point without resolving it**.
  Analysis, conclusions, and discussion questions come afterwards in a
  separate "Part B: Casewriter's Analysis" (the role of an HBS teaching
  note).
- References as **numbered endnotes** (superscripts in text:
  `<sup>1</sup>`), Chicago notes style (§13).
- Prose budget: Part A ≈ 1,200–2,000 words; Part B ≈ 800–1,500 words.
  Every sentence must earn its place: no filler, no marketing tone.
- **Do not** use the HBS logo, the words "Harvard Business School" as a
  header, or an HBS-style case number. Include the disclaimer in cell 1.

### 9.2 Cell plan

**Title block**

1. **[md]** Title: "Racing the Reset: Planning 2027 Around AI Usage
   Limits". Line: `Prepared by {AUTHOR_NAME} · {today's date} · v1.0`.
   Italic disclaimer: "Written in the style of the Harvard Business School
   case method for discussion and self-study; not affiliated with or
   endorsed by Harvard Business School. The protagonist and company are
   fictional. Nothing here is legal advice."
2. **[code]** Imports + load `config.CALENDAR_CSV` with
   `parse_dates=["date_time"]`; assert 8,760 rows.

**Part A: The Case**

3. **[md] Opening (150–250 words).** {PROTAGONIST}, a data analyst at
   {SETTING}, is mid-way through a quarter-end analysis with an AI
   assistant when the usage limit runs out ("resets in N hours"). There is
   a deadline. Raise the two questions: *How many resets will I really get
   in 2027, and how should I plan around them?* and *Which timing tricks
   are allowed?* End the paragraph on the decision.
4. **[md] Background: consumer AI subscriptions and usage limits.**
   Terms from §2.1; the shared 5-hour + weekly structure across the three
   providers, with endnotes [S1, S3–S5]; the fact that limits changed
   often in 2025–2026.
5. **[md] The Simulation.** What the calendar is (one row per hour of
   2027, flags for resets), the xlsx origin, the pandas rebuild and the
   `week_num` defect found (one sentence, refer to notebook 1.0). Then
   **Exhibit 1: Assumptions and definitions** (markdown table: 5-hour
   window, weekly window, grid anchor, "union" definition, timezone,
   year boundary convention: the 00:00 1 Jan 2027 row counts as a reset,
   as in the xlsx). Then a 2–3 sentence **method note** on why no
   hypothesis tests (§2.6).
6. **[md] heading "How Many Resets in a Year? (Q1)"** + one framing
   sentence.
7. **[code] Exhibit 2:** table with rows `5-hour reset`, `Weekly reset`,
   `Any reset (union)`, `Sum (5-hour + weekly)`, `Overlap (both in the
   same hour)`; column `Resets in 2027`. `display` it.
8. **[code] Exhibit 3:** line chart of the running cumulative count
   (`cumsum`) over `date_time` for the three reset types (5-hour, weekly,
   union). Use a log-scale y-axis (`ax.set_yscale("log")`) because the
   weekly series is ~30× smaller; add a legend. Save with
   `save_exhibit`.
9. **[md]** Source/Note lines + 2–3 sentence takeaway (past tense, as
   part of the story: what {PROTAGONIST} found).
10. **[md] heading "Month by Month (Q2)"**.
11. **[code] Exhibit 4:** heatmap, rows = 3 reset types, columns = months,
    `row_normalize=True`.
12. **[code] Exhibit 5:** descriptive table across months per reset type:
    min, max, mean (1 decimal), std (1 decimal), and the month(s) at min
    and max.
13. **[md]** Source/Note + takeaway (link month length 28/30/31 days to
    the counts: 672/720/744 hours ÷ 5).
14. **[md] heading "Week by Week (Q3)"**.
15. **[code] Exhibit 6:** heatmap, rows = 3 reset types, columns =
    `week_num` 1–53, `row_normalize=True`, `figsize=(18, 3.5)`. Note line
    flags partial weeks 1 and 53.
16. **[code] Exhibit 7:** table: distribution of 5-hour resets per **full**
    week (weeks 2–52): `value_counts()` of weekly totals (expect two
    values only, because 168 ÷ 5 = 33.6).
17. **[code] Exhibit 8:** heatmap, rows = `hour_of_day` 0–23, columns =
    day of week (Mon→Sun), values = count of 5-hour resets in 2027,
    `figsize=(8, 9)`. Shows that on a fixed 5-hour grid the reset clock
    time rotates through every hour (24 is not a multiple of 5).
18. **[md]** Source/Note + takeaway for Exhibits 6–8.
19. **[md] heading "When Does Your Week Reset? (S1)"**.
20. **[code] Exhibit 9:** for each anchor offset in `range(0, 168, 24)`
    compute `weekly = ((n - offset) % 168 == 0) & (n >= offset)`; label
    each anchor by the weekday of row `n == offset` plus " 00:00"; heatmap
    rows = anchor weekday (Mon→Sun), columns = months, values = weekly
    resets.
21. **[md]** Source/Note + takeaway (some months get 4 weekly resets,
    others 5, depending on the anchor day).
22. **[md] heading "Round-the-Clock vs. the Workday (S2)"**.
23. **[code] Exhibit 10:** heatmap, rows = `Continuous 24/7 (theoretical
    max)` = `is_hourly_reset` and `Workday Mon–Fri 09:00–17:00` =
    (`day_of_week_num < 5`) & (`hour_of_day` in
    `WORKDAY_SESSION_START_HOURS`); columns = months; values = 5-hour
    windows started. `row_normalize=False`. Add the annual totals in the
    Note line. Rule explained in markdown: the first message at 09:00
    opens a window that resets at 14:00; the second window (14:00–19:00)
    covers the rest of the workday, so two windows per workday.
    Public holidays are ignored.
24. **[md]** Source/Note + takeaway (ratio of workday to theoretical
    maximum).
25. **[md] heading "Is Timing the Reset Allowed? (C1)"** + **Exhibit 11:
    compliance matrix** (markdown table, built per §11), followed by a
    3–5 sentence summary and "This is not legal advice."
26. **[md] The Decision.** What {PROTAGONIST} had to weigh: options such
    as (A) work continuously and accept interruptions; (B) plan heavy
    tasks right after the weekly reset and open 5-hour windows
    deliberately by hand; (C) buy official extra usage or upgrade where
    offered; (D) split work across separate, legitimate subscriptions
    from different providers. End with the open question. Do **not**
    recommend here.

**Part B: Casewriter's Analysis**

27. **[md] Conclusions** per §10.1.
28. **[md] Limitations** per §10.2.
29. **[md] Discussion Questions** (4–5 numbered questions, for example
    "If your weekly reset fell on Monday 00:00 instead of Friday, how would
    you re-plan a 5-week month?").
30. **[md] Endnotes** (numbered, Chicago, in order of first use).
31. **[md] Appendix A: Excel → pandas formula map** (copy of §3 table,
    link to notebook 1.0).
32. **[code] Appendix B: Reproducibility:** print Python, pandas, numpy,
    matplotlib, seaborn versions and the run timestamp.

**Check:** executes top to bottom; 6 PNGs in `reports/figures/`
(Exhibits 3, 4, 6, 8, 9, 10; table exhibits 1, 2, 5, 7, 11 are displayed
only);
every exhibit has a Source line; every endnote number in the text has an
entry in Endnotes and vice versa.

---

## 10. Conclusions and limitations (what to write in Part B)

### 10.1 Conclusions (5–8 bullets, each with a number from the exhibits)

Must cover, in this order:

1. **Q1:** annual counts (5-hour, weekly, union) and the overlap, stated
   as a **theoretical maximum** under continuous use.
2. **Q2:** the monthly range and why (month length); which month is
   lowest.
3. **Q3:** typical full-week count (two possible values), the partial
   weeks, and that a fixed 5-hour grid rotates through every clock hour.
4. **S1:** the weekly reset day changes how many weekly resets a month
   gets (4 vs 5). Tell the reader to check their own reset time in the
   provider's usage settings.
5. **S2:** the realistic workday count vs. the theoretical maximum (ratio).
6. **C1:** one-sentence compliance verdict summary.
7. **Recommendation for the analyst** (planning rules, e.g. schedule the
   heaviest AI-assisted work right after the weekly reset; keep a buffer
   before deadlines; track usage on the provider's usage page), clearly
   marked as the casewriter's view.

### 10.2 Limitations (bullet list; include all that apply)

1. Fixed-grid upper bound; real 5-hour windows start at the first message,
   so real counts are lower.
2. Reset count ≠ capacity; per-window allowance is not published and
   depends on model, features, and context.
3. Weekly anchor is account-specific; baseline (Friday 00:00) is
   arbitrary.
4. Weekly and 5-hour limits interact: hitting the weekly cap makes later
   5-hour resets useless until the weekly reset. Consumption is not
   modelled.
5. Policies change often (2025–2026 history); 2027 is a projection; all
   sources are dated by access date.
6. Timezone-naive; regions with daylight saving time would have one 23-h
   and one 25-h day.
7. Year-boundary conventions: 1 Jan 00:00 counted as a reset; carry-over
   from 2026 ignored; WEEKNUM partial weeks 1 and 53.
8. Source xlsx `week_num` defect (52 rows), corrected in pandas.
9. Paid resets, extra-usage purchases, promotions, and peak-hour
   adjustments are not modelled.
10. The compliance review reads public terms at one point in time; it is
    not legal advice and may differ by region (e.g. separate EEA/UK
    terms).

---

## 11. Compliance review method (C1) (Phase 3)

### 11.1 What "reset" tactics to assess

| ID | Tactic |
|---|---|
| T1 | Waiting for the reset and planning work around known reset times |
| T2 | Manually opening a 5-hour window early (sending a first message at a chosen time so the reset lands when needed) |
| T3 | Automating T2 with a script, bot, or scheduler that uses a consumer subscription login/token |
| T4 | Using several accounts, or sharing one account, to multiply limits |
| T5 | Buying official extra usage / paid resets / upgrading, where offered |
| T6 | This project itself: an offline calendar simulation (no contact with any service) |

### 11.2 Verdict scale

`Allowed` (intended or explicitly offered mechanism) · `Likely allowed`
(normal human use; no clause applies) · `Unclear` (a clause could
plausibly apply; ask provider support) · `Prohibited` (a clause applies
directly).

### 11.3 Steps

1. Open every source in §13 tagged *limits* or *terms*. If a URL fails
   (404 etc.), drop it; do not substitute a guessed URL. If you have no web
   access, use the quotes in §13 and mark them "as verified by the
   instruction author on 2026-12-18".
2. Log each source in `references/sources.md`: provider, document title,
   URL, effective/updated date shown on the page, **your access date**,
   the exact clause (≤ 2 sentences), tactic IDs it bears on.
3. Fill Exhibit 11: rows T1–T6, columns OpenAI / Google / Anthropic; each
   cell = verdict + endnote number. Start from these **provisional**
   verdicts and change one only if the text you read supports a different
   verdict:
   - T1: Allowed (all). T6: Allowed (all).
   - T2: Likely allowed (all).
   - T3: Anthropic **Prohibited** (automated or non-human access clause);
     OpenAI and Google **Unclear**.
   - T4: OpenAI **Prohibited** ("circumvent any rate limits or
     restrictions"); Anthropic **Prohibited** for sharing credentials,
     **Unclear** for one person with several accounts; Google **Unclear**.
   - T5: **Allowed** where the provider offers it; write "Not offered"
     if you cannot find an official page for it.
4. Note that OpenAI has separate EEA/Switzerland/UK terms; Google's
   Generative AI Prohibited Use Policy shows an update effective
   **5 January 2027**, so read the version in force for 2027.

---

## 12. `references/sources.md` format

```markdown
| # | Provider | Document | URL | Effective/updated | Accessed | Clause (verbatim) | Tactics |
|---|---|---|---|---|---|---|---|
```

---

## 13. Sources

Cite only public, accessible pages. Chicago notes style, e.g.:

> 1. Anthropic, "How Do Usage and Length Limits Work?," Claude Help
> Center, accessed December 18, 2026,
> https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work.

Status: ✅ = opened and confirmed by the instruction author on 2026-12-18;
🔎 = found via search, **open it before citing**.

| ID | Tag | Source | Status | Key content |
|---|---|---|---|---|
| S1 | limits | Anthropic, "How do usage and length limits work?", https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work | ✅ | "Paid plans have two types of usage limits: a session limit that resets every five hours, and weekly limits that reset once every week." · "The period starts when you send your first message, and your limit resets in full five hours later." · "Weekly limits reset at a fixed time each week that is assigned to your account." |
| S2 | terms | Anthropic, "Consumer Terms of Service" (effective Oct 8, 2025), https://www.anthropic.com/legal/consumer-terms | ✅ | §3: "Except when you are accessing our Services via an Anthropic API Key or where we otherwise explicitly permit it, … to access the Services through automated or non-human means, whether through a bot, script, or otherwise." · §2: "You may not share your Account login information, Anthropic API key, or Account credentials with anyone else." · §3 also prohibits "bypassing any of our systems or protective measures". No clause names usage limits explicitly. |
| S3 | limits | OpenAI, "Codex Pricing", https://developers.openai.com/codex/pricing | 🔎 | Codex usage limits by plan (5-hour and weekly). |
| S4 | limits | TechRepublic, "OpenAI Brings Back 5-Hour Codex Limit for ChatGPT Plus", https://www.techrepublic.com/article/news-openai-five-hour-codex-limit-chatgpt-plus/ | 🔎 | 5-hour window restored for Plus on Aug 25 (2026) after a weekly-only period. |
| S5 | limits | Google, "Gemini Apps limits & feature availability", https://support.google.com/gemini/answer/16275805 | ✅ | "Your limit refreshes every 5 hours until you reach your weekly limit." · AI Plus: "2x higher than standard limits". · "If you reach your five hour or weekly usage limits you can upgrade … or wait until your model limit is refreshed." |
| S6 | terms | OpenAI, "Terms of Use" (effective Jan 1, 2026), https://openai.com/policies/row-terms-of-use/ | ✅ | Prohibited: "Interfere with or disrupt our Services, including circumvent any rate limits or restrictions or bypass any protective measures …". EEA/Switzerland/UK residents use separate EU terms. |
| S7 | terms | Google, "Generative AI Prohibited Use Policy", https://policies.google.com/terms/generative-ai/use-policy | ✅ | §2.2 "Abuse of, harm to, interference with, or disruption to Google's or others' infrastructure or services." · §2.3 "Circumvention of abuse protections or safety filters". Update effective Jan 5, 2027. No clause names usage limits. |
| S8 | terms | Google, "Google Terms of Service", https://policies.google.com/terms | 🔎 | General acceptable-use terms for Google services. |
| S9 | method | DrivenData, "Cookiecutter Data Science", https://cookiecutter-data-science.drivendata.org/ | ✅ | Directory structure; notebook naming "a number (for ordering), the creator's initials, and a short `-` delimited description". |
| S10 | method | G. van Rossum, B. Warsaw, A. Coghlan, "PEP 8 – Style Guide for Python Code", https://peps.python.org/pep-0008/ | 🔎 | Python style guide. |
| S11 | method | Astral, "Configuring Ruff", https://docs.astral.sh/ruff/configuration/ | ✅ | "Ruff has built-in support for linting and formatting Jupyter Notebooks, which are linted and formatted by default on version 0.6.0 and higher." |
| S12 | method | Astral, "uv documentation", https://docs.astral.sh/uv/ | 🔎 | Python package and project manager; lockfiles; Python version management. |
| S13 | method | Microsoft, "WEEKNUM function", https://support.microsoft.com/en-us/office/weeknum-function-e5c43a03-b4ab-426c-b411-b18c13c75340 | ✅ | return_type 1 (default): week begins Sunday; "The week containing January 1 is the first week of the year, and is numbered week 1." |
| S14 | method | Microsoft Learn, "Floating-point arithmetic may give inaccurate results in Excel", https://learn.microsoft.com/en-us/office/troubleshoot/excel/floating-point-arithmetic-inaccurate-result | 🔎 | Binary floating-point rounding in Excel. |
| S15 | method | Harvard T.H. Chan School of Public Health Case Library, "Writing a Teaching Case", https://caseresources.hsph.harvard.edu/sites/projects.iq.harvard.edu/files/caseresources-rebuild/files/writing_a_teaching_case.pdf | 🔎 | Case as a story from the protagonist's viewpoint. |
| S16 | method | Yale School of Management, "Case Study Basics", https://som.yale.edu/faculty-research-centers/cases/approach/case-study-basics | 🔎 | Case length and exhibits conventions. |
| S17 | method | pandas, "pandas.date_range", https://pandas.pydata.org/docs/reference/api/pandas.date_range.html | 🔎 | Exact hourly timestamps. |
| S18 | method | seaborn, "seaborn.heatmap", https://seaborn.pydata.org/generated/seaborn.heatmap.html | 🔎 | Heatmap API. |

Endnote numbers in the notebooks are assigned in order of first use; they
are **not** the S-IDs above.

---

## 14. Out of scope (do not do)

- Hypothesis tests, p-values, regression, Monte Carlo, ML models.
- Any API call, scraping, or automation against an AI provider.
- Pricing comparisons between plans.
- Dashboards or extra file formats beyond those listed (`.ipynb`, paired
  `.py`, `.csv`, `.png`, one `.html` export).
- Editing the original xlsx or anything in `data/raw/`.

---

## 15. Phases and Definition of Done

| Phase | Work | Gate (must pass) |
|---|---|---|
| 1 | Environment + structure (§4, §5) | import check prints `ok`; tree matches §5 |
| 2 | Notebook 1.0 (§7) | runs clean; asserts pass; 2 CSVs written |
| 3 | Compliance sources (§11, §12) | `references/sources.md` complete; every row has URL + access date + verbatim clause |
| 4 | Notebook 2.0 Part A + exhibits (§8, §9) | runs clean; exhibits saved; Source lines present |
| 5 | Notebook 2.0 Part B (§10) | conclusions cite exhibit numbers; limitations ≥ 8 items; endnotes match |
| 6 | Quality pass | `ruff check` and `ruff format --check` clean; HTML export exists |
| 7 | README + CLAUDE.md final (§5.4, §5.5) | commands in README run as written |

**Definition of Done**

- [ ] Both notebooks execute top-to-bottom with outputs saved.
- [ ] All §3.2 values asserted in notebook 1.0 and re-checked in 2.0.
- [ ] Q1, Q2, Q3, S1, S2, C1 each answered by at least one numbered
      Exhibit plus a written takeaway.
- [ ] Heatmaps used for Q2, Q3, S1, S2; no hypothesis tests anywhere.
- [ ] Notebook 2.0 follows §9.1 (opening decision, past tense case body,
      exhibits with Source lines, Part B, numbered Chicago endnotes,
      disclaimer, no HBS branding).
- [ ] Every cited URL was opened (or is ✅ in §13) and is logged in
      `references/sources.md`.
- [ ] Ruff clean (PEP 8, line length 79).
- [ ] Original `2027_reset_simulations.xlsx` unchanged.
- [ ] Final message to the user: list of files created, the Q1 numbers,
      any check that needed a deviation, and anything left unverified.
