"""PySpark cleaning and feature engineering."""
import pandas as pd
from pyspark.sql import SparkSession
from sqlalchemy import create_engine
from config.settings import DB_PATH, TABLE_NAME, PROCESSED_DIR

def clean_and_engineer():
    engine = create_engine(f"sqlite:///{DB_PATH}")
    df = pd.read_sql(TABLE_NAME, engine)
    spark = SparkSession.builder.master("local[*]").appName("merchant").getOrCreate()
    sdf = spark.createDataFrame(df)
    pdf = sdf.toPandas()
    pdf["InvoiceDate"] = pd.to_datetime(pdf["InvoiceDate"])
    pdf["Month"] = pdf["InvoiceDate"].dt.to_period("M").astype(str)
    features = (
        pdf.groupby(["Merchant", "Month"])
        .agg(
            spend=("Amount", "sum"),
            txns=("Amount", "count"),
            avg_basket=("Amount", "mean"),
        )
        .reset_index()
    )
    features["mom_delta"] = features.groupby("Merchant")["spend"].pct_change().fillna(0)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    features.to_csv(PROCESSED_DIR / "features.csv", index=False)
    spark.stop()
    return features
