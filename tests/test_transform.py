import pandas as pd
from src.transform import clean_ventas, clean_clientes


def test_clean_ventas_descarta_duplicados_y_montos_invalidos():
    df = pd.DataFrame([
        {"id_venta": 1, "id_cliente": 1, "id_producto": 1, "fecha": "2025-01-05", "cantidad": 2, "precio_unitario": 10000},
        {"id_venta": 1, "id_cliente": 1, "id_producto": 1, "fecha": "2025-01-05", "cantidad": 2, "precio_unitario": 10000},
        {"id_venta": 2, "id_cliente": 1, "id_producto": 2, "fecha": "2025-01-06", "cantidad": -1, "precio_unitario": 5000},
        {"id_venta": 3, "id_cliente": 2, "id_producto": 1, "fecha": "2025-01-07", "cantidad": 1, "precio_unitario": 10000},
    ])
    limpio, reporte = clean_ventas(df)
    assert len(limpio) == 2
    assert reporte["duplicados"] == 1
    assert limpio["total"].tolist() == [20000.0, 10000.0]


def test_clean_clientes_completa_ciudad_faltante():
    df = pd.DataFrame([
        {"id_cliente": 1, "nombre": " Ana ", "ciudad": None, "segmento": "retail"},
    ])
    limpio = clean_clientes(df)
    assert limpio.iloc[0]["ciudad"] == "Sin Ciudad"
    assert limpio.iloc[0]["nombre"] == "Ana"
