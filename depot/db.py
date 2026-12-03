import csv
import sqlite3
from pathlib import Path

from flask import current_app

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "parts.csv"

SCHEMA = """
CREATE TABLE IF NOT EXISTS parts (
    sku TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    qty INTEGER NOT NULL,
    bin TEXT NOT NULL,
    supplier TEXT NOT NULL
);
"""


def connect(path):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def get_db():
    return connect(current_app.config["DATABASE"])


def init_db(path):
    """Create the parts table and load the sample CSV the first time."""
    conn = connect(path)
    conn.executescript(SCHEMA)
    if conn.execute("SELECT COUNT(*) FROM parts").fetchone()[0] == 0:
        with open(CSV_PATH, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        conn.executemany(
            "INSERT INTO parts (sku, name, category, qty, bin, supplier)"
            " VALUES (:sku, :name, :category, :qty, :bin, :supplier)",
            rows,
        )
        conn.commit()
    conn.close()
