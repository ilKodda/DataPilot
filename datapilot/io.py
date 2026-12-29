"""Data input helpers."""

from os import PathLike
from pathlib import Path
from typing import IO, Any

import pandas as pd


def load_data(source: str | PathLike[str] | IO[Any], sheet_name: str | int = 0) -> pd.DataFrame:
    """Load a CSV or Excel file from a path or named file-like object."""
    name = getattr(source, "name", source)
    suffix = Path(str(name)).suffix.lower()

    if suffix == ".csv":
        return pd.read_csv(source)
    if suffix in {".xls", ".xlsx"}:
        return pd.read_excel(source, sheet_name=sheet_name)
    raise ValueError("Unsupported file format. Please provide a CSV or Excel file.")
