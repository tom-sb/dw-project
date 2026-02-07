from etl.extract.read_raw_catalog_orders import read_catalog_orders_raw
from etl.transform.clean_catalog_orders import clean_catalog_orders
from etl.load.load_catalog_orders import load_catalog_orders

def run_catalog():
    df = read_catalog_orders_raw()
    df = clean_catalog_orders(df)
    load_catalog_orders(df)
