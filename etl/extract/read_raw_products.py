import pandas as pd
from etl.load.db import ENGINE

def read_products_raw():

    return pd.read_sql(
        "SELECT * FROM staging.products",
        ENGINE
    )
