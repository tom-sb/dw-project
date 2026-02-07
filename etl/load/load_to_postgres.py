from sqlalchemy import create_engine

ENGINE = create_engine(
    "postgresql+psycopg2://dw_user:dw_pass@localhost:5432/dw"
)

def load_df(df, table_name, schema, if_exists="append"):
    with ENGINE.begin() as conn:
        df.to_sql(
            table_name,
            conn,
            schema=schema,
            if_exists=if_exists,
            index=False,
            method="multi",
            chunksize=500
        )
