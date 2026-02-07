INSERT INTO dw.dim_tiempo (fecha, dia, mes, anio)
SELECT DISTINCT
    fecha,
    EXTRACT(DAY   FROM fecha)::INT AS dia,
    EXTRACT(MONTH FROM fecha)::INT AS mes,
    EXTRACT(YEAR  FROM fecha)::INT AS anio
FROM (
    -- Fechas desde web_orders
    SELECT
        DATE(order_date) AS fecha
    FROM staging.web_orders
    WHERE order_date IS NOT NULL

    UNION

    -- Fechas desde catalog_orders
    SELECT
        DATE(order_date) AS fecha
    FROM staging.catalog_orders
    WHERE order_date IS NOT NULL
) t
ON CONFLICT (fecha) DO NOTHING;
