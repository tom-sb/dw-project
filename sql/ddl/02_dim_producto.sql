CREATE TABLE dw.dim_producto (
    producto_key SERIAL PRIMARY KEY,
    product_id VARCHAR(50) NOT NULL,      -- clave natural
    nombre TEXT,
    categoria TEXT,
    provedor TEXT,
    precio_lista NUMERIC(10,2),
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
