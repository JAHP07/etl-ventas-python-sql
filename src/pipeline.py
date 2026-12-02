"""Orquesta el ETL completo: extract -> transform -> load -> reporte."""
import argparse
import sqlite3
from pathlib import Path

from src.extract import extract_all
from src.transform import clean_ventas, build_dimensions
from src.load import create_dw, load_tables, DB_PATH


def run_pipeline() -> dict:
    raw = extract_all()
    ventas_limpias, quality = clean_ventas(raw["ventas"])
    dims = build_dimensions(raw["clientes"], raw["productos"], ventas_limpias)

    fact = ventas_limpias[["id_venta", "id_cliente", "id_producto", "fecha",
                            "cantidad", "total"]].copy()
    # SQLite guarda fechas como texto ISO
    fact["fecha"] = fact["fecha"].astype(str)

    conn = create_dw()
    counts = load_tables(conn, dims, fact)
    conn.close()

    return {"calidad": quality, "cargadas": counts, "db": str(DB_PATH)}


def report() -> str:
    conn = sqlite3.connect(DB_PATH)
    total = conn.execute("SELECT COUNT(*), ROUND(SUM(total), 2) FROM fact_ventas").fetchone()
    top_ciudad = conn.execute("""
        SELECT c.ciudad, ROUND(SUM(f.total), 2) AS total
        FROM fact_ventas f JOIN dim_cliente c ON f.id_cliente = c.id_cliente
        GROUP BY c.ciudad ORDER BY total DESC LIMIT 1
    """).fetchone()
    top_producto = conn.execute("""
        SELECT p.nombre, ROUND(SUM(f.total), 2) AS total
        FROM fact_ventas f JOIN dim_producto p ON f.id_producto = p.id_producto
        GROUP BY p.nombre ORDER BY total DESC LIMIT 1
    """).fetchone()
    conn.close()
    return (
        f"Ventas cargadas: {total[0]} | Total vendido: ${total[1]:,.0f}\n"
        f"Top ciudad: {top_ciudad[0]} (${top_ciudad[1]:,.0f})\n"
        f"Top producto: {top_producto[0]} (${top_producto[1]:,.0f})"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="ETL de ventas a DW SQLite")
    parser.add_argument("--report", action="store_true", help="Muestra el reporte al final")
    args = parser.parse_args()

    result = run_pipeline()
    print(f"Calidad: {result['calidad']}")
    print(f"Cargadas: {result['cargadas']}")
    print(f"DW creado en: {result['db']}")
    if args.report:
        print("\n--- Reporte ---")
        print(report())


if __name__ == "__main__":
    main()
