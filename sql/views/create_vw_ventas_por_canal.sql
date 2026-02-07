CREATE OR REPLACE VIEW dw.vw_ventas_por_canal AS
SELECT
  canal_key,
  nombre_canal,
  SUM(cantidad)     AS unidades,
  SUM(total_venta) AS ventas
FROM dw.vw_ventas
GROUP BY
  canal_key,
  nombre_canal;
