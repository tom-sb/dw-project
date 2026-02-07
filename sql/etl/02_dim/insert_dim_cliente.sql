INSERT INTO dw.dim_cliente (cliente_id)
SELECT DISTINCT cliente_id
FROM (
    -- Web orders
    SELECT
        TRIM(LOWER(customer)) AS cliente_id
    FROM staging.web_orders
    WHERE customer IS NOT NULL

    UNION

    -- Catalog orders
    SELECT
        TRIM(LOWER(customer)) AS cliente_id
    FROM staging.catalog_orders
    WHERE customer IS NOT NULL
) t
ON CONFLICT (cliente_id) DO NOTHING;
