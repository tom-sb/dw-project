from etl.pipelines.etl_catalog_orders import run_catalog
from etl.pipelines.etl_products import run_products
from etl.pipelines.etl_web_orders import run_web

if __name__ == "__main__":
    run_catalog()
    run_products()
    run_web()
