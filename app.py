"""Streamlit interface for the DataPilot toolkit."""

import pandas as pd
import streamlit as st

from datapilot import create_plot, handle_missing_values, missing_values, remove_duplicates, summarize
from datapilot.io import load_data

st.set_page_config(page_title="DataPilot", page_icon="🧭", layout="wide")
st.title("🧭 DataPilot")
st.caption("Clean, explore, and visualize your data.")

uploaded_file = st.file_uploader("Upload a CSV or Excel file", type=["csv", "xls", "xlsx"])
if uploaded_file is None:
    st.info("Upload a CSV or Excel file to get started.")
    st.stop()

try:
    data = load_data(uploaded_file)
except (ValueError, pd.errors.ParserError, OSError) as error:
    st.error(f"Could not read the uploaded file: {error}")
    st.stop()

st.subheader("Preview")
st.dataframe(data.head(100), use_container_width=True)
st.write(f"{len(data):,} rows · {len(data.columns):,} columns")

st.subheader("Missing values")
st.dataframe(missing_values(data), hide_index=True, use_container_width=True)
strategy_label = st.selectbox(
    "Handle missing values",
    ["Keep unchanged", "Drop rows with missing values", "Fill numeric values with median",
     "Fill values with mode", "Fill with a constant"],
)
if strategy_label != "Keep unchanged":
    strategy = {
        "Drop rows with missing values": "drop",
        "Fill numeric values with median": "median",
        "Fill values with mode": "mode",
        "Fill with a constant": "constant",
    }[strategy_label]
    fill_value = st.text_input("Replacement value", "Missing") if strategy == "constant" else "Missing"
    data = handle_missing_values(data, strategy=strategy, fill_value=fill_value)

if st.checkbox("Remove duplicate rows"):
    data = remove_duplicates(data)

st.subheader("Cleaned data")
st.dataframe(data.head(100), use_container_width=True)

st.subheader("Statistical summary")
st.dataframe(summarize(data), use_container_width=True)

st.subheader("Interactive visualization")
if len(data.columns) > 0:
    chart_type = st.selectbox("Chart type", ["bar", "line", "scatter", "histogram", "box"])
    x_column = st.selectbox("X column", data.columns, key="x_column")
    y_column = None
    if chart_type in {"line", "scatter", "box"}:
        candidates = [column for column in data.columns if column != x_column]
        if not candidates:
            st.info("Select a chart type that does not require a separate Y column.")
        else:
            y_column = st.selectbox("Y column", candidates)
    if chart_type not in {"line", "scatter", "box"} or y_column is not None:
        st.plotly_chart(create_plot(data, chart_type, x_column, y_column), use_container_width=True)

st.download_button(
    "Download cleaned data as CSV",
    data.to_csv(index=False).encode("utf-8"),
    file_name="datapilot_cleaned.csv",
    mime="text/csv",
)
