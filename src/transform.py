"""Transform: limpieza, validación y construcción del modelo estrella."""
import pandas as pd


def clean_ventas(ventas: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Limpia ventas y devuelve (df_limpio, reporte_de_calidad)."""
    original = len(ventas)
    df = ventas.copy()

    # 1. Normalizar fechas (acepta YYYY-MM-DD y DD/MM/YYYY)
    df["fecha"] = pd.to_datetime(df["fecha"], format="mixed", errors="coerce")
    invalid_dates = int(df["fecha"].isna().sum())
    df = df.dropna(subset=["fecha"])

    # 2. Eliminar duplicados exactos por id_venta
    before_dedup = len(df)
    df = df.drop_duplicates(subset=["id_venta"], keep="first")
    duplicates = before_dedup - len(df)

    # 3. Descartar montos inválidos
    df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce")
    df["precio_unitario"] = pd.to_numeric(df["precio_unitario"], errors="coerce")
    df = df.dropna(subset=["cantidad", "precio_unitario"])
    df = df[df["cantidad"] > 0]
    df = df[df["precio_unitario"] > 0]
    invalid_amounts = original - invalid_dates - duplicates - len(df)

    # 4. Calcular total
    df["total"] = (df["cantidad"] * df["precio_unitario"]).round(2)
    df["fecha"] = df["fecha"].dt.date

    report = {
        "filas_originales": original,
        "filas_validas": len(df),
        "fechas_invalidas": invalid_dates,
        "duplicados": duplicates,
        "montos_invalidos": max(invalid_amounts, 0),
    }
    return df, report


def clean_clientes(clientes: pd.DataFrame) -> pd.DataFrame:
    df = clientes.copy()
    df["ciudad"] = df["ciudad"].fillna("Sin ciudad").str.strip().str.title()
    df["nombre"] = df["nombre"].str.strip()
    df["segmento"] = df["segmento"].fillna("General").str.strip().str.title()
    return df.drop_duplicates(subset=["id_cliente"], keep="first")


def build_dimensions(clientes: pd.DataFrame, productos: pd.DataFrame,
                     ventas: pd.DataFrame) -> dict[str, pd.DataFrame]:
    dim_cliente = clean_clientes(clientes)
    dim_producto = productos.copy().drop_duplicates(subset=["id_producto"], keep="first")

    fechas = pd.DataFrame({"fecha": pd.to_datetime(ventas["fecha"]).dt.date.unique()})
    fechas["fecha"] = pd.to_datetime(fechas["fecha"])
    fechas["anio"] = fechas["fecha"].dt.year
    fechas["mes"] = fechas["fecha"].dt.month
    fechas["trimestre"] = fechas["fecha"].dt.quarter
    fechas["fecha"] = fechas["fecha"].dt.date
    dim_fecha = fechas.sort_values("fecha").reset_index(drop=True)

    return {
        "dim_cliente": dim_cliente,
        "dim_producto": dim_producto,
        "dim_fecha": dim_fecha,
    }
