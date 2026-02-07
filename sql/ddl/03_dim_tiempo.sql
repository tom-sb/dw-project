CREATE TABLE dw.dim_tiempo (
    tiempo_key SERIAL PRIMARY KEY,
    fecha DATE NOT NULL,
    dia INT,
    mes INT,
    anio INT
);


