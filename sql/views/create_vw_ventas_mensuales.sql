CREATE OR REPLACE VIEW dw.vw_ventas_mensuales AS
SELECT
  anio,
  mes,
  SUM(cantidad)     AS unidades,
  SUM(total_venta) AS ventas
FROM dw.vw_ventas
GROUP BY
  anio,
  mes
ORDER BY
  anio,
  mes;
