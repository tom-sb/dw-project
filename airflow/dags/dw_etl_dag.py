import sys
import os

# PRIMERO agregar el path
sys.path.append('/opt/airflow/dw-project')

# Luego los imports
from airflow import DAG
from airflow.providers.postgres.operators.postgres import PostgresOperator
from airflow.operators.python import PythonOperator
from datetime import datetime


BASE_PATH = "/opt/airflow/dw-project/sql"

from etl.pipelines.etl_catalog_orders import run_catalog
from etl.pipelines.etl_web_orders import run_web
from etl.pipelines.etl_products import run_products








default_args = {
    "owner": "dw",
    "start_date": datetime(2025, 1, 1),
    "retries": 1
}


with DAG(
    dag_id="dw_full_pipeline",
    default_args=default_args,
    schedule_interval=None,  # manual por ahora
    catchup=False,
    tags=["dw"]
) as dag:

    # -------------------
    # STAGING (LOAD)
    # -------------------
    load_web_orders = PostgresOperator(
        task_id="load_web_orders",
        postgres_conn_id="dw_postgres",
        sql=f"{BASE_PATH}/etl/load/20_copy_web_orders.sql"
    )

    load_catalog_orders = PostgresOperator(
        task_id="load_catalog_orders",
        postgres_conn_id="dw_postgres",
        sql=f"{BASE_PATH}/etl/load/21_copy_catalog_orders.sql"
    )

    load_products = PostgresOperator(
        task_id="load_products",
        postgres_conn_id="dw_postgres",
        sql=f"{BASE_PATH}/etl/load/22_copy_products.sql"
    )

    # -------------------
    # TRANSFORM de catalog_orders (parseo y limpieza básica)
    # -------------------
    transform_catalog = PostgresOperator(
        task_id="transform_catalog_orders",
        postgres_conn_id="dw_postgres",
        sql=f"{BASE_PATH}/etl/transform/31_parse_catalog_orders.sql"
    )


    # -------------------
    # TRANSFORM con panda limpio y enriquecido (ejemplo de PythonOperator)
    # -------------------

    # 1. Extract RAW → Staging
    pipeline_products = PythonOperator(
        task_id='pipeline_products',
        python_callable=run_products
    )

    pipeline_catalog = PythonOperator(
        task_id='pipeline_catalog',
        python_callable=run_catalog
    )

    pipeline_web = PythonOperator(
        task_id='pipeline_web',
        python_callable=run_web
    )



    # -------------------
    # DIMENSIONS
    # -------------------
    dim_tiempo = PostgresOperator(
        task_id="load_dim_tiempo",
        postgres_conn_id="dw_postgres",
        sql=f"{BASE_PATH}/etl/02_dim/insert_dim_tiempo.sql"
    )

    dim_producto = PostgresOperator(
        task_id="load_dim_producto",
        postgres_conn_id="dw_postgres",
        sql=f"{BASE_PATH}/etl/02_dim/insert_dim_producto.sql"
    )

    dim_cliente = PostgresOperator(
        task_id="load_dim_cliente",
        postgres_conn_id="dw_postgres",
        sql=f"{BASE_PATH}/etl/02_dim/insert_dim_cliente.sql"
    )

    # -------------------
    # FACT
    # -------------------
    fact_ventas = PostgresOperator(
        task_id="load_fact_ventas",
        postgres_conn_id="dw_postgres",
        sql=f"{BASE_PATH}/etl/03_fact/insert_fact_ventas.sql"
    )

    # -------------------
    # ORQUESTACIÓN
    # -------------------
    # 1. Loads -> Transform
    [load_web_orders, load_catalog_orders, load_products] >> transform_catalog


    # 2. Transform -> Pipelines
    transform_catalog >> [pipeline_products, pipeline_catalog, pipeline_web]


    # 3. Pipelines -> Dimensiones
    pipelines = [pipeline_products, pipeline_catalog, pipeline_web]
    dims = [dim_tiempo, dim_producto, dim_cliente]

    for p in pipelines:
        for d in dims:
            p >> d


    # 4. Dimensiones -> Fact
    [dim_tiempo, dim_producto, dim_cliente] >> fact_ventas
