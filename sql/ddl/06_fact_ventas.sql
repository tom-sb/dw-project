CREATE TABLE dw.fact_ventas (
    venta_key SERIAL PRIMARY KEY,

    producto_key INT NOT NULL,
    tiempo_key INT NOT NULL,
    canal_key INT NOT NULL,
    cliente_key INT,

    cantidad INT,
    total_venta NUMERIC(12,2),

    fecha_carga TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_producto
        FOREIGN KEY (producto_key) REFERENCES dw.dim_producto(producto_key),

    CONSTRAINT fk_tiempo
        FOREIGN KEY (tiempo_key) REFERENCES dw.dim_tiempo(tiempo_key),

    CONSTRAINT fk_canal
        FOREIGN KEY (canal_key) REFERENCES dw.dim_canal(canal_key),

    CONSTRAINT fk_cliente
        FOREIGN KEY (cliente_key) REFERENCES dw.dim_cliente(cliente_key)
);
