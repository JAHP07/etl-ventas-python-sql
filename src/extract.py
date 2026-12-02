"""Extract: lee los CSV en bruto desde data/raw/."""
from pathlib import Path
import pandas as pd

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"


def read_csv(name: str) -> pd.DataFrame:
    path = RAW_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"No existe {path}")
    return pd.read_csv(path)


def extract_all() -> dict[str, pd.DataFrame]:
    """Devuelve un dict con clientes, productos y ventas en bruto."""
    return {
        "clientes": read_csv("clientes.csv"),
        "productos": read_csv("productos.csv"),
        "ventas": read_csv("ventas.csv"),
    }
