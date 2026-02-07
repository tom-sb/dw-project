import pandas as pd

def clean_web_orders(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia y normaliza la tabla web_orders
    """

    # 1️⃣ Normalizar columnas
    df.columns = df.columns.str.lower().str.strip()

    # 2️⃣ Convertir tipos
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

    # Mantener solo fecha (sin hora)
    df["order_date"] = df["order_date"].dt.date  # esto deja tipo 'datetime.date'

    df["qty"] = pd.to_numeric(df["qty"], errors="coerce")
    df["inv"] = pd.to_numeric(df["inv"], errors="coerce")

    # 3️⃣ Normalizar strings
    df["category"] = df["category"].astype(str).str.lower().str.strip()
    df["pcode"] = df["pcode"].astype(str).str.upper().str.strip()
    df["customer"] = df["customer"].astype(str).str.title().str.strip()

    # 4️⃣ Flags de calidad de datos
    df["dq_invalid_qty"] = (df["qty"] <= 0) | (df["qty"].isna())
    df["dq_invalid_date"] = df["order_date"].isna()
    df["dq_missing_pcode"] = df["pcode"].isna() | (df["pcode"] == "")
    df["dq_unknown_category"] = df["category"].isna() | (df["category"] == "")

    # 5️⃣ Corregir categorías comunes con errores de tipeo
    category_map = {
        "pet": "pets",
        "tosy": "toys",
        "gardenings": "gardening",
        "sport": "sports"
    }
    df["category"] = df["category"].replace(category_map)

    # 6️⃣ Eliminar duplicados exactos si existen
    df = df.drop_duplicates(subset=["inv", "pcode", "order_date", "customer"])

    return df

