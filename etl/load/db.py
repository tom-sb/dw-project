from sqlalchemy import create_engine
import os

DB_USER = os.getenv("DB_USER", "dw_user")
DB_PASS = os.getenv("DB_PASS", "dw_pass")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "dw")

ENGINE = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)
