"""Run SQL analysis."""
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
from config.settings import DB_PATH

def run_sql_analyses():
    engine = create_engine(f"sqlite:///{DB_PATH}")
    results = {}
    for sql_file in Path("sql").glob("*.sql"):
        query = sql_file.read_text()
        results[sql_file.stem] = pd.read_sql(query, engine)
    return results
