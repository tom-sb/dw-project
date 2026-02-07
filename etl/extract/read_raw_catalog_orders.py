import pandas as pd
from etl.load.db import ENGINE


def read_catalog_orders_raw():
    return pd.read_sql(
        "SELECT * FROM staging.catalog_orders",
        ENGINE
    )

#import pandas as pd
#from etl.load.db import ENGINE


#def read_catalog_orders_raw():
 #   query = """
 #   SELECT line
 #   FROM staging.catalog_orders_raw
 #   """
 #   return pd.read_sql(query, ENGINE)



