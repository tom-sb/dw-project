import pandas as pd
from etl.load.db import ENGINE

def read_web_orders_raw():
    return pd.read_sql(
        "SELECT * FROM staging.web_orders",
        ENGINE
    )
