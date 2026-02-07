from etl.load.load_to_postgres import load_df

def load_products(df):
    print("a")
    load_df(
        df=df,
        table_name="products",
        schema="staging",
        if_exists="replace"
    )
    print("b")
