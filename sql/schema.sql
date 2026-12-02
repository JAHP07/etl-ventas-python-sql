-- Modelo estrella para el DW de ventas
CREATE TABLE dim_cliente (
    id_cliente INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    ciudad TEXT NOT NULL,
    segmento TEXT NOT NULL
);

CREATE TABLE dim_producto (
    id_producto INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL,
    precio_unitario REAL NOT NULL
);

CREATE TABLE dim_fecha (
    fecha DATE PRIMARY KEY,
    anio INTEGER NOT NULL,
    mes INTEGER NOT NULL,
    trimestre INTEGER NOT NULL
);

CREATE TABLE fact_ventas (
    id_venta INTEGER PRIMARY KEY,
    id_cliente INTEGER NOT NULL REFERENCES dim_cliente(id_cliente),
    id_producto INTEGER NOT NULL REFERENCES dim_producto(id_producto),
    fecha DATE NOT NULL REFERENCES dim_fecha(fecha),
    cantidad INTEGER NOT NULL CHECK (cantidad > 0),
    total REAL NOT NULL CHECK (total > 0)
);
