from etl.extract.read_raw_web_orders import read_web_orders_raw
from etl.transform.clean_web_orders import clean_web_orders
from etl.load.load_web_orders import load_web_orders

def run_web():
    raw = read_web_orders_raw()
    clean = clean_web_orders(raw)
    load_web_orders(clean)


