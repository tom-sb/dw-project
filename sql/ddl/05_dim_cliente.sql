CREATE TABLE dw.dim_cliente (
    cliente_key SERIAL PRIMARY KEY,
    cliente_id VARCHAR(50),
    nombre TEXT,
    ciudad TEXT,
    segmento TEXT
);

