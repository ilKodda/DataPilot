"""Check an exported CSV against the 100-lot exercise, using only Python."""
import argparse
import csv
import statistics
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path

SOURCE = Path(__file__).with_name("lotes.csv")
COLUMNS = {"lote", "linea", "peso_g", "defectos"}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, strict=True)
        fields = reader.fieldnames or []
        if len(fields) != len(COLUMNS) or set(fields) != COLUMNS:
            raise ValueError("Se esperan lote,linea,peso_g,defectos separados por comas.")
        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Fila incompleta o con campos extra en la línea {reader.line_num}.")
            try:
                weight = Decimal(row["peso_g"]) if row["peso_g"].strip() else None
                defects = Decimal(row["defectos"])
                if not defects.is_finite() or (weight is not None and not weight.is_finite()):
                    raise InvalidOperation
            except InvalidOperation:
                raise ValueError(f"Valor numérico inválido en la línea {reader.line_num}.") from None
            rows.append((row["lote"], row["linea"], weight, defects))
        return rows


def main():
    parser = argparse.ArgumentParser(description="Comprueba el ejercicio de los 100 lotes.")
    parser.add_argument("resultado", nargs="?", type=Path, help="CSV limpio de DataPilot")
    args = parser.parse_args()
    try:
        source = read_csv(SOURCE)
        unique = list(dict.fromkeys(source))
        expected = [row for row in unique if row[2] is not None]
        if (len(source), len(unique), len(expected)) != (103, 100, 96):
            raise ValueError("Revisa que lotes.csv sea el archivo original del ejercicio.")
        if args.resultado:
            actual = Counter(read_csv(args.resultado))
            target = Counter(expected)
            if actual != target:
                missing, extra = target - actual, actual - target
                for label, diff in [("Faltan", missing), ("Sobran o cambiaron", extra)]:
                    if diff:
                        examples = ", ".join(row[0] for row in list(diff)[:5])
                        print(f"{label} {sum(diff.values())} filas. Ejemplos: {examples}")
                return 1
            print("Correcto. Las 96 filas coinciden con el resultado esperado.")
        else:
            print("Referencia calculada con lotes.csv. Para comprobar tu CSV, agrega su ruta.")
        weights = [row[2] for row in expected]
        print(f"Media: {statistics.mean(weights):.3f} g")
        print(f"Mediana: {statistics.median(weights):.3f} g")
        print(f"Desviación estándar muestral: {statistics.stdev(weights):.3f} g")
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
