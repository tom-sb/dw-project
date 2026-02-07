CREATE OR REPLACE VIEW dw.vw_ventas AS
SELECT
  t.fecha,
  t.anio,
  t.mes,

  c.cliente_key,
  c.cliente_id,

  p.producto_key,
  p.product_id,
  p.nombre        AS nombre_producto,
  p.categoria,
  p.provedor,
  p.precio_lista,

  ca.canal_key,
  ca.canal        AS nombre_canal,

  f.cantidad,
  f.total_venta
FROM dw.fact_ventas f
JOIN dw.dim_tiempo   t  ON f.tiempo_key   = t.tiempo_key
JOIN dw.dim_cliente  c  ON f.cliente_key  = c.cliente_key
JOIN dw.dim_producto p  ON f.producto_key = p.producto_key
JOIN dw.dim_canal    ca ON f.canal_key    = ca.canal_key;
