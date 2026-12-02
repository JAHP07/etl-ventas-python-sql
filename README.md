# ETL de Ventas — Python + SQL

Pipeline ETL completo en Python que toma ventas en bruto (CSV, como si vinieran de Excel / formularios), las limpia y valida, y las carga en un Data Warehouse con modelo estrella en SQLite.

Inspirado en trabajo real de práctica en el área de Normalización de una financiera en Santiago: integrar varias fuentes, eliminar la consolidación manual en Excel y dejar datos confiables para reportes. **Los datos de este repo son sintéticos**, no son datos reales de ninguna empresa.

## Qué hace

```
data/raw/*.csv  →  extract (pandas)  →  transform (limpieza + validación)
                →  load (SQLite, modelo estrella)  →  consultas / KPIs
```

- **Extract:** lee `clientes.csv`, `productos.csv` y `ventas.csv`.
- **Transform:** normaliza fechas, elimina duplicados, descarta montos <= 0, completa datos faltantes y calcula `total = cantidad * precio_unitario`.
- **Load:** crea `dw_ventas.db` con:
  - `dim_cliente` (id_cliente, nombre, ciudad, segmento)
  - `dim_producto` (id_producto, nombre, categoria, precio_unitario)
  - `dim_fecha` (fecha, año, mes, trimestre)
  - `fact_ventas` (id_venta, id_cliente, id_producto, fecha, cantidad, total)
- **Calidad:** el pipeline registra cuántas filas entraron, cuántas se descartaron y por qué, y falla si la calidad baja de un umbral.

## Resultado de ejemplo

Con los datos de ejemplo (216 filas en bruto):

| KPI | Valor |
|---|---|
| Ventas cargadas | 200 |
| Filas descartadas | 16 (8 duplicadas, 5 con monto inválido, 3 con fecha inválida) |
| Total vendido | $44.991.230 |

Consultas de ejemplo en `sql/queries.sql`: ventas por ciudad, top 5 productos, ventas por mes.

## Cómo correrlo

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Correr el pipeline
python -m src.pipeline

# 3. Ver el reporte
python -m src.pipeline --report

# 4. Correr los tests
pytest -q
```

Sin dependencias externas de nube: SQLite viene incluido, no necesitas servidor.

## Con Docker

```bash
docker build -t etl-ventas .
docker run --rm -v "$PWD/data:/app/data" etl-ventas
```

## Estructura

```
├── src/
│   ├── extract.py      # Lectura de CSVs
│   ├── transform.py    # Limpieza, validación y modelo estrella
│   ├── load.py         # Creación del DW y carga
│   └── pipeline.py     # Orquesta ETL + reporte
├── data/raw/           # Datos de ejemplo (sintéticos)
├── sql/
│   ├── schema.sql      # DDL del modelo estrella
│   └── queries.sql     # KPIs de ejemplo
├── tests/
│   └── test_transform.py
├── Dockerfile
└── requirements.txt
```

## Tecnologías

Python 3.12 · Pandas · SQLite · SQL · Docker · pytest

## Autor

Jonathan Huenuanca — Ingeniero en Informática (INACAP), Analista / Ingeniero de Datos Jr.
