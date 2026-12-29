"""Missing-value and duplicate-row handling."""

from typing import Any, Literal

import pandas as pd

MissingStrategy = Literal["drop", "mean", "median", "mode", "constant"]


def missing_values(data: pd.DataFrame) -> pd.DataFrame:
    """Return missing-value counts and percentages for every column."""
    counts = data.isna().sum()
    return pd.DataFrame(
        {
            "missing_count": counts,
            "missing_percent": (counts / len(data) * 100) if len(data) else 0.0,
        }
    ).rename_axis("column").reset_index()


def handle_missing_values(
    data: pd.DataFrame,
    strategy: MissingStrategy = "drop",
    fill_value: Any = "Missing",
) -> pd.DataFrame:
    """Return a cleaned copy using row removal or a per-column fill strategy.

    Mean and median are applied to numeric columns; mode and constant apply to
    all columns. All-null columns cannot be filled with a mode.
    """
    if strategy not in {"drop", "mean", "median", "mode", "constant"}:
        raise ValueError(f"Unknown missing-value strategy: {strategy}")

    result = data.copy()
    if strategy == "drop":
        return result.dropna()
    if strategy in {"mean", "median"}:
        numeric = result.select_dtypes(include="number").columns
        fill = result[numeric].mean() if strategy == "mean" else result[numeric].median()
        result[numeric] = result[numeric].fillna(fill)
    elif strategy == "mode":
        for column in result.columns:
            modes = result[column].mode(dropna=True)
            if not modes.empty:
                result[column] = result[column].fillna(modes.iloc[0])
    else:
        result = result.fillna(fill_value)
    return result


def remove_duplicates(data: pd.DataFrame, keep: Literal["first", "last", False] = "first") -> pd.DataFrame:
    """Return a copy with duplicate rows removed."""
    return data.drop_duplicates(keep=keep).copy()
