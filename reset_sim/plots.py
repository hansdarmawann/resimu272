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
