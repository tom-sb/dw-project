INSERT INTO dw.fact_ventas (
    producto_key,
    tiempo_key,
    canal_key,
    cliente_key,
    cantidad,
    total_venta
)
SELECT
    COALESCE(dp.producto_key, -1) AS producto_key,
    COALESCE(dt.tiempo_key,  -1)  AS tiempo_key,
    dc.canal_key                  AS canal_key,
    COALESCE(dcl.cliente_key, -1) AS cliente_key,
    f.cantidad,
    (f.cantidad * dp.precio_lista)::NUMERIC(12,2) AS total_venta
FROM (

    /* =========================
       WEB ORDERS
       ========================= */
    SELECT
        pcode,
        DATE(order_date) AS fecha,
        qty::INT         AS cantidad,
        TRIM(LOWER(customer)) AS cliente_id,
        'WEB'            AS canal
    FROM staging.web_orders
    WHERE order_date IS NOT NULL
      AND pcode IS NOT NULL

    UNION ALL

    /* =========================
       CATALOG ORDERS
       ========================= */
    SELECT
        pcode,
        DATE(order_date) AS fecha,
        qty::INT         AS cantidad,
        TRIM(LOWER(customer)) AS cliente_id,
        'CATALOG'        AS canal
    FROM staging.catalog_orders
    WHERE order_date IS NOT NULL
      AND pcode IS NOT NULL

) f
LEFT JOIN dw.dim_producto dp
       ON dp.product_id = TRIM(LOWER(f.pcode))

LEFT JOIN dw.dim_tiempo dt
       ON dt.fecha = f.fecha

LEFT JOIN dw.dim_cliente dcl
       ON dcl.cliente_id = f.cliente_id

JOIN dw.dim_canal dc
     ON dc.canal = f.canal;
