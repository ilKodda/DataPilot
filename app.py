"""Streamlit interface for the DataPilot toolkit."""

from pathlib import Path
from zipfile import BadZipFile

import pandas as pd
import streamlit as st

from datapilot import create_plot, handle_missing_values, missing_values, remove_duplicates, summarize
from datapilot.io import load_data

st.set_page_config(page_title="DataPilot", page_icon="🧭", layout="wide")
st.title("🧭 DataPilot")
st.caption("Clean, explore, and visualize your data.")

demo = st.toggle("Try the 100-lot example · Probar con 100 lotes")
if demo:
    uploaded_file = Path(__file__).parent / "examples" / "estadistica" / "lotes.csv"
    st.caption("Datos ficticios · 100 lotes de tres líneas de producción.")
    with st.expander("Guía rápida en español", expanded=True):
        st.write(
            "Selecciona **Drop rows with missing values** y activa **Remove duplicate rows**. "
            "Comprueba cuántos lotes tienen un peso válido. Los ceros en defectos sí cuentan."
        )
        st.write("Para comparar los pesos entre líneas, elige **box**, X = **linea**, Y = **peso_g**.")
else:
    uploaded_file = st.file_uploader("Upload a CSV or Excel file", type=["csv", "xls", "xlsx"])
if uploaded_file is None:
    st.info("Upload a CSV or Excel file to get started.")
    st.stop()

try:
    data = load_data(uploaded_file)
except (ValueError, pd.errors.ParserError, OSError, BadZipFile) as error:
    st.error(f"Could not read the uploaded file: {error}")
    st.stop()

if data.empty:
    st.warning("This file has no data rows. Choose a populated CSV or Excel sheet.")
    st.stop()

original_count = len(data)
st.subheader("Preview")
st.dataframe(data.head(100), use_container_width=True)
st.write(f"{len(data):,} rows · {len(data.columns):,} columns")

st.subheader("Missing values")
st.dataframe(missing_values(data), hide_index=True, use_container_width=True)
strategy_label = st.selectbox(
    "Handle missing values",
    ["Keep unchanged", "Drop rows with missing values", "Fill numeric values with mean", "Fill numeric values with median",
     "Fill values with mode", "Fill with a constant"],
)
if strategy_label != "Keep unchanged":
    strategy = {
        "Drop rows with missing values": "drop",
        "Fill numeric values with mean": "mean",
        "Fill numeric values with median": "median",
        "Fill values with mode": "mode",
        "Fill with a constant": "constant",
    }[strategy_label]
    fill_value = st.text_input("Replacement value", "Missing") if strategy == "constant" else "Missing"
    data = handle_missing_values(data, strategy=strategy, fill_value=fill_value)

deduplicate = st.checkbox("Remove duplicate rows")
if deduplicate:
    data = remove_duplicates(data)

st.subheader("Cleaned data")
st.caption(f"{len(data):,} rows remaining · {original_count - len(data):,} removed")
if data.empty:
    st.warning("No rows remain. Try another missing-value strategy.")
    st.stop()
if demo and strategy_label == "Drop rows with missing values" and deduplicate:
    weight = data["peso_g"]
    columns = st.columns(3)
    columns[0].metric("Media", f"{weight.mean():.3f} g")
    columns[1].metric("Mediana", f"{weight.median():.3f} g")
    columns[2].metric("Desviación estándar muestral", f"{weight.std():.3f} g")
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
    file_name="limpio.csv" if demo else "datapilot_cleaned.csv",
    mime="text/csv",
)
