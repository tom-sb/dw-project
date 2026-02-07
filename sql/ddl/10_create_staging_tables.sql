CREATE TABLE IF NOT EXISTS staging.web_orders (
    id           INTEGER,
    inv          NUMERIC,
    pcode        TEXT,
    order_date   TIMESTAMP,
    category     TEXT,
    qty          NUMERIC,
    customer     TEXT
);


CREATE TABLE IF NOT EXISTS staging.catalog_orders (
    id          INTEGER,
    inv         NUMERIC,
    order_date  TIMESTAMP,
    category    TEXT,
    pcode       TEXT,
    qty         NUMERIC,
    custnum     TEXT
);


CREATE TABLE IF NOT EXISTS staging.products (
    id          INTEGER,
    category    TEXT,
    prod_name   TEXT,
    precio      REAL,
    costo      REAL,
    pcode       TEXT,
    proveedor   TEXT
);


