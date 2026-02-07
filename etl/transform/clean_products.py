import pandas as pd

def clean_products(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia y normaliza la tabla de productos
    """

    # 1️⃣ Normalizar nombres de columnas
    df.columns = df.columns.str.lower().str.strip()

    # 2️⃣ Convertir a tipos correctos
    df["precio"] = pd.to_numeric(df["precio"], errors="coerce")
    df["costo"]  = pd.to_numeric(df["costo"], errors="coerce")

    # 3️⃣ Normalizar strings
    df["prod_name"] = df["prod_name"].astype(str).str.strip().str.title()
    df["category"]  = df["category"].astype(str).str.strip().str.lower()
    df["pcode"]     = df["pcode"].astype(str).str.strip().str.upper()
    df["proveedor"] = df["proveedor"].astype(str).str.strip()

    # 3️⃣b Normalizar el campo proveedor para DW
    df["proveedor_clean"] = (
        df["proveedor"]
        .str.lower()  # pasar a minúsculas
        .str.replace(r',?\s*(inc|inc\.|incorporated|co|company|co\.)\.?$', '', regex=True)  # quitar sufijos
        .str.strip()  # eliminar espacios
    )

    # 3️⃣c Mapear nombres irregulares a nombres consistentes
    PROVEEDOR_MAP = {
        "lands alive!": "lands alive",
        "lands alive": "lands alive",
        "flowers, etc.": "flowers etc",
        "software america": "software america",
        "jj higgins": "jj higgins",
        "hardware concepts": "hardware concepts",
        "yard machines": "yard machines",
        "snipper": "snipper"
    }
    df["proveedor_clean"] = df["proveedor_clean"].replace(PROVEEDOR_MAP)

    # 4️⃣ Flags de calidad
    df["dq_invalid_price"] = df["precio"] <= 0
    df["dq_invalid_cost"]  = df["costo"] <= 0
    df["dq_missing_pcode"] = df["pcode"].isna() | (df["pcode"] == "")
    df["dq_missing_category"] = df["category"].isna() | (df["category"] == "")

    # 5️⃣ Eliminar duplicados por código de producto
    df = df.drop_duplicates(subset=["pcode"])

    return df


