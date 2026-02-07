from etl.load.load_to_postgres import load_df

def load_catalog_orders(df):
    load_df(
        df=df,
        table_name="catalog_orders",
        schema="staging",
        if_exists="replace"
    )
    
