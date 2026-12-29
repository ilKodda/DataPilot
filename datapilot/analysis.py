"""Statistical summary helpers."""

import pandas as pd


def summarize(data: pd.DataFrame) -> pd.DataFrame:
    """Return descriptive statistics for numeric and non-numeric columns."""
    return data.describe(include="all").transpose()
