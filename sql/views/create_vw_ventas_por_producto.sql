CREATE OR REPLACE VIEW dw.vw_ventas_por_producto AS
SELECT
  producto_key,
  nombre_producto,
  SUM(cantidad)     AS unidades,
  SUM(total_venta) AS ventas
FROM dw.vw_ventas
GROUP BY
  producto_key,
  nombre_producto;
