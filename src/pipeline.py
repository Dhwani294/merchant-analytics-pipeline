from src.utils import setup_logging
from src.ingestion import ingest
from src.cleaning import clean_and_engineer
from src.analysis import run_sql_analyses
from src.modeling import build_models
from src.visualization import create_visualizations
from src.export import export_tableau

def main():
    setup_logging()
    ingest()
    clean_and_engineer()
    run_sql_analyses()
    metrics = build_models()
    create_visualizations()
    export_tableau()
    print(metrics)

if __name__ == "__main__":
    main()
