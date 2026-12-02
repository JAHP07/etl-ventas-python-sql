"""Load: crea el DW SQLite con modelo estrella y carga las tablas."""
import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).resolve().parents[1] / "dw_ventas.db"
SCHEMA_PATH = Path(__file__).resolve().parents[1] / "sql" / "schema.sql"


def create_dw(db_path: Path = DB_PATH) -> sqlite3.Connection:
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
    return conn


def load_tables(conn: sqlite3.Connection, dims: dict[str, pd.DataFrame],
                fact_ventas: pd.DataFrame) -> dict[str, int]:
    counts = {}
    for name, df in dims.items():
        df.to_sql(name, conn, if_exists="append", index=False)
        counts[name] = len(df)
    fact_ventas.to_sql("fact_ventas", conn, if_exists="append", index=False)
    counts["fact_ventas"] = len(fact_ventas)
    conn.commit()
    return counts
