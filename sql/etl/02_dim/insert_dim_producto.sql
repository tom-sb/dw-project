INSERT INTO dw.dim_producto (
    product_id,
    nombre,
    categoria,
    provedor,
    precio_lista
)
SELECT DISTINCT
    TRIM(LOWER(pcode))            AS product_id,
    TRIM(prod_name)               AS nombre,
    TRIM(category)                AS categoria,
    TRIM(proveedor)               AS provedor,
    precio::NUMERIC(10,2)         AS precio_lista
FROM staging.products
WHERE pcode IS NOT NULL
ON CONFLICT (product_id) DO NOTHING;
