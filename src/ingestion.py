"""Download/generate and load transaction data."""
import numpy as np
import pandas as pd
from sqlalchemy import create_engine
from config.settings import DB_PATH, TABLE_NAME, RAW_DIR

def generate_sample_data(n=5000):
    rng = np.random.default_rng(42)
    dates = pd.date_range("2024-01-01", periods=365, freq="D")
    df = pd.DataFrame({
        "InvoiceDate": rng.choice(dates, n),
        "CustomerID": rng.integers(10000, 11000, n),
        "Country": rng.choice(["UK", "France", "Germany", "Spain"], n),
        "Quantity": rng.integers(1, 20, n),
        "UnitPrice": rng.uniform(1, 200, n).round(2),
        "Description": rng.choice(["Electronics", "Fashion", "Home", "Food"], n),
    })
    df["Amount"] = df["Quantity"] * df["UnitPrice"]
    df["Merchant"] = "Merchant_" + (df["CustomerID"] % 50).astype(str)
    return df

def ingest():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    df = generate_sample_data()
    df.to_csv(RAW_DIR / "online_retail_sample.csv", index=False)
    engine = create_engine(f"sqlite:///{DB_PATH}")
    df.to_sql(TABLE_NAME, engine, if_exists="replace", index=False)
    return df
