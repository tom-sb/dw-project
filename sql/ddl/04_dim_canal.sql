CREATE TABLE dw.dim_canal (
    canal_key SERIAL PRIMARY KEY,
    canal TEXT NOT NULL
);


INSERT INTO dw.dim_canal (canal) VALUES
('WEB'),
('CATALOGO');
