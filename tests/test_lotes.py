"""Exercise the teaching example from the UI to the exported CSV."""
from pathlib import Path
import subprocess
import sys

from streamlit.testing.v1 import AppTest

from datapilot import handle_missing_values, load_data, remove_duplicates


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "estadistica"


def test_lot_example_and_csv_verifier(tmp_path):
    raw = load_data(EXAMPLE / "lotes.csv")
    valid = handle_missing_values(raw, "drop")
    clean = remove_duplicates(valid)
    assert (len(raw), len(valid), len(clean)) == (103, 99, 96)
    assert clean.lote.is_unique
    assert (clean.defectos == 0).sum() == 19

    export = tmp_path / "limpio.csv"
    command = [sys.executable, str(EXAMPLE / "verificar.py"), str(export)]
    clean.to_csv(export, index=False)
    subprocess.run(command, check=True)
    # Preserve the row count while duplicating one lot and losing another.
    clean.iloc[0] = clean.iloc[1]
    clean.to_csv(export, index=False)
    assert subprocess.run(command, check=False).returncode == 1


def test_streamlit_demo():
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20).run()
    app.toggle[0].set_value(True).run()
    app.selectbox[0].select("Drop rows with missing values")
    app.checkbox[0].check().run()
    assert not app.exception
    assert [item.value for item in app.metric] == ["499.101 g", "499.250 g", "3.688 g"]
    assert len(app.dataframe[2].value) == 96
    app.selectbox[1].select("box").run()
    app.selectbox[2].select("linea").run()
    app.selectbox[3].select("peso_g").run()
    assert not app.exception
    assert len(app.get("plotly_chart")) == 1
