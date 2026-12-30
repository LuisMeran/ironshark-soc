"""Ejecuta el ejemplo de triaje localmente sin enviar datos a la red."""
import csv
import sqlite3
from pathlib import Path

base = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE eventos (utc TEXT, cuenta TEXT, origen TEXT, resultado TEXT)")
with (base / "eventos.csv").open(encoding="utf-8", newline="") as archivo:
    filas = csv.DictReader(archivo)
    db.executemany("INSERT INTO eventos VALUES (:utc,:cuenta,:origen,:resultado)", filas)

consulta = (base / "consulta.sql").read_text(encoding="utf-8")
for utc, cuenta, origen, fallos in db.execute(consulta):
    print(f"{utc} UTC | {cuenta} | {origen} | {fallos} fallos previos")
db.close()
