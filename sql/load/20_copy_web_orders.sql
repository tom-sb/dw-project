SET datestyle = 'DMY';
\copy staging.web_orders(id,inv,pcode,order_date,category,qty,customer) FROM '/data/raw/web_orders.csv' DELIMITER ';' CSV HEADER;
