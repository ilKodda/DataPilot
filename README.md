# DataPilot

DataPilot is an open-source Python toolkit and Streamlit app for cleaning,
exploring, and visualizing tabular data. It supports CSV and Excel files,
missing-value inspection and handling, duplicate removal, descriptive
statistics, and interactive Plotly charts.

## Installation

Requires Python 3.10 or newer.

```bash
git clone https://github.com/ilKodda/DataPilot.git
cd DataPilot
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Run the web app

```bash
streamlit run app.py
```

Upload a `.csv`, `.xls`, or `.xlsx` file, inspect missing values, choose how
to handle them, optionally remove duplicate rows, and review the summary and
interactive charts. The cleaned result can be downloaded as a CSV. A small
sample file is available at [`data/example.csv`](data/example.csv).

## Use the Python toolkit

```python
from datapilot import (
    create_plot,
    handle_missing_values,
    missing_values,
    remove_duplicates,
    summarize,
)
from datapilot.io import load_data

data = load_data("data/example.csv")
print(missing_values(data))
cleaned = handle_missing_values(data, strategy="median")
cleaned = remove_duplicates(cleaned)
print(summarize(cleaned))
figure = create_plot(cleaned, chart_type="scatter", x="age", y="score")
figure.show()
```

`handle_missing_values` supports `drop`, `mean`, `median`, `mode`, and
`constant`. Mean and median fill numeric columns; mode and constant fill all
columns. All functions leave their input DataFrame unchanged.

## Run tests

```bash
python -m pytest
```

GitHub Actions runs the pytest suite on Python 3.10, 3.11, and 3.12 for pushes
and pull requests.
