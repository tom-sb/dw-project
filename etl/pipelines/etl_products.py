#from etl.extract.read_raw_products import read_products_raw
#from etl.transform.clean_products import clean_products
#from etl.load.load_to_postgres import load_dataframe

from etl.transform.clean_products import clean_products
from etl.extract.read_raw_products import read_products_raw
from etl.load.load_products import load_products

def run_products():
    raw = read_products_raw()
    clean = clean_products(raw)
    load_products(clean)
