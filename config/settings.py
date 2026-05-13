from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs" / "visualizations"
DB_PATH = BASE_DIR / "data" / "merchant_analytics.db"
TABLE_NAME = "transactions"
