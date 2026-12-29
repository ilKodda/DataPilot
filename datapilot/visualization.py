"""Interactive Plotly visualizations."""

from typing import Literal

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

ChartType = Literal["bar", "line", "scatter", "histogram", "box"]


def create_plot(
    data: pd.DataFrame,
    chart_type: ChartType,
    x: str,
    y: str | None = None,
) -> go.Figure:
    """Create an interactive Plotly chart from selected dataframe columns."""
    if x not in data.columns:
        raise ValueError(f"Unknown x column: {x}")
    if y is not None and y not in data.columns:
        raise ValueError(f"Unknown y column: {y}")

    chart_functions = {
        "bar": px.bar,
        "line": px.line,
        "scatter": px.scatter,
        "histogram": px.histogram,
        "box": px.box,
    }
    if chart_type not in chart_functions:
        raise ValueError(f"Unknown chart type: {chart_type}")
    if chart_type in {"line", "scatter", "box"} and y is None:
        raise ValueError(f"A y column is required for a {chart_type} chart.")

    return chart_functions[chart_type](data, x=x, y=y)
