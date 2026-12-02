-- KPIs de ejemplo sobre el DW

-- 1. Ventas por ciudad
SELECT c.ciudad, COUNT(*) AS n_ventas, ROUND(SUM(f.total), 2) AS total
FROM fact_ventas f
JOIN dim_cliente c ON f.id_cliente = c.id_cliente
GROUP BY c.ciudad
ORDER BY total DESC;

-- 2. Top 5 productos por ventas
SELECT p.nombre, p.categoria, ROUND(SUM(f.total), 2) AS total
FROM fact_ventas f
JOIN dim_producto p ON f.id_producto = p.id_producto
GROUP BY p.nombre, p.categoria
ORDER BY total DESC
LIMIT 5;

-- 3. Ventas por mes
SELECT d.anio, d.mes, ROUND(SUM(f.total), 2) AS total
FROM fact_ventas f
JOIN dim_fecha d ON f.fecha = d.fecha
GROUP BY d.anio, d.mes
ORDER BY d.anio, d.mes;

-- 4. Ticket promedio por segmento de cliente
SELECT c.segmento, ROUND(AVG(f.total), 2) AS ticket_promedio
FROM fact_ventas f
JOIN dim_cliente c ON f.id_cliente = c.id_cliente
GROUP BY c.segmento;
