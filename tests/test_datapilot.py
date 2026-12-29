from io import BytesIO, StringIO

import pandas as pd
import pytest

from datapilot import (
    create_plot,
    handle_missing_values,
    missing_values,
    remove_duplicates,
    summarize,
)
from datapilot.io import load_data


def test_loads_csv_and_excel():
    csv = StringIO("value,label\n1,a\n2,b\n")
    csv.name = "example.csv"
    assert load_data(csv).shape == (2, 2)

    excel = BytesIO()
    pd.DataFrame({"value": [1, 2]}).to_excel(excel, index=False)
    excel.name = "example.xlsx"
    excel.seek(0)
    assert load_data(excel)["value"].tolist() == [1, 2]


def test_rejects_unsupported_file():
    with pytest.raises(ValueError, match="CSV or Excel"):
        load_data("data.json")


def test_loads_legacy_excel(monkeypatch):
    expected = pd.DataFrame({"value": [1]})
    monkeypatch.setattr(pd, "read_excel", lambda source, sheet_name=0: expected)
    assert load_data("legacy.xls") is expected


def test_missing_value_detection_and_handling():
    data = pd.DataFrame({"number": [1.0, None, 3.0], "label": ["a", None, "a"]})
    report = missing_values(data).set_index("column")
    assert report.loc["number", "missing_count"] == 1
    assert report.loc["label", "missing_percent"] == pytest.approx(100 / 3)

    median = handle_missing_values(data, "median")
    assert median.loc[1, "number"] == 2.0
    assert pd.isna(median.loc[1, "label"])
    mode = handle_missing_values(data, "mode")
    assert mode.loc[1, "label"] == "a"
    assert len(handle_missing_values(data, "drop")) == 2
    assert handle_missing_values(data, "constant", "n/a").loc[1, "label"] == "n/a"


def test_duplicate_removal_and_summary():
    data = pd.DataFrame({"number": [1, 1, 3], "label": ["a", "a", "b"]})
    cleaned = remove_duplicates(data)
    assert len(cleaned) == 2
    assert len(data) == 3
    assert summarize(data).loc["number", "mean"] == pytest.approx(5 / 3)


def test_creates_interactive_plot_and_validates_columns():
    data = pd.DataFrame({"category": ["a", "b"], "value": [1, 2]})
    assert create_plot(data, "bar", "category", "value").data
    with pytest.raises(ValueError, match="Unknown x column"):
        create_plot(data, "bar", "missing")
    with pytest.raises(ValueError, match="y column is required"):
        create_plot(data, "scatter", "category")
