\copy staging.products(id,category,prod_name,precio,costo,pcode,proveedor) FROM '/data/raw/products.csv' DELIMITER ',' CSV HEADER;



