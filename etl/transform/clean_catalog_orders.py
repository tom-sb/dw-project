import pandas as pd

def clean_catalog_orders(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpieza de catálogo de órdenes con alta calidad
    - Convierte fechas
    - Normaliza strings
    - Genera flags de calidad
    """

    df = df.copy()

    # 1️⃣ Fecha: convertir order_date_raw a datetime y quedarnos solo con día/mes/año
    if "order_date_raw" in df.columns:
        df["order_date"] = (
            pd.to_datetime(
                df["order_date_raw"].astype(str).str.replace('"', '', regex=False),
                format="%m/%y/%d %H:%M:%S",
                errors="coerce"
            )
            .dt.date  # solo día/mes/año
        )
    else:
        df["order_date"] = pd.NaT

    # 2️⃣ Tipos numéricos
    for col in ["id", "inv", "qty"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # 3️⃣ Normalización de strings
    if "category" in df.columns:
        df["category"] = df["category"].astype(str).str.strip().str.lower()
    else:
        df["category"] = None

    if "pcode" in df.columns:
        df["pcode"] = df["pcode"].astype(str).str.strip().str.upper()
    else:
        df["pcode"] = None

    if "customer" in df.columns:
        df["customer"] = df["customer"].astype(str).str.strip()
    else:
        df["customer"] = None

    # 4️⃣ Normalización semántica de categorías
    category_map = {
        "toy": "toys",
        "toys": "toys",
        "pet": "pets",
        "pest": "pets",
        "pets": "pets",
        "software": "software",
        "softwars": "software",
        "collectible": "collectibles",
        "collectibles": "collectibles",
        "colectibles": "collectibles",
        "gardening": "gardening",
        "sports": "sports"
    }
    df["category_clean"] = df["category"].map(category_map)

    # 5️⃣ Flags de calidad (sin eliminar datos)
    df["dq_invalid_qty"] = df["qty"].le(0) | df["qty"].isna()
    df["dq_invalid_date"] = df["order_date"].isna()
    df["dq_unknown_category"] = df["category_clean"].isna()
    df["dq_invalid_pcode"] = df["pcode"].str.len() < 4
    return df
