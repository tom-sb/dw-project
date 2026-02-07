DROP TABLE IF EXISTS staging.catalog_orders;

CREATE TABLE staging.catalog_orders AS
SELECT
  NULLIF(trim(split_part(clean_line, ',', 1)), '')::int        AS id,
  NULLIF(trim(split_part(clean_line, ',', 2)), '')::numeric    AS inv,
  trim(split_part(clean_line, ',', 3))                         AS order_date_raw,
  trim(split_part(clean_line, ',', 4))                         AS category,
  trim(split_part(clean_line, ',', 5))                         AS pcode,
  NULLIF(trim(split_part(clean_line, ',', 6)), '')::numeric    AS qty,
  NULLIF(trim(split_part(clean_line, ',', 7)), '')::int        AS customer
FROM (
  SELECT
    trim(regexp_replace(line, '"', '', 'g')) AS clean_line
  FROM staging.catalog_orders_raw
  WHERE line IS NOT NULL
) t
-- ignoramos header y filas corruptas
WHERE trim(split_part(clean_line, ',', 1)) ~ '^[0-9]+$';
