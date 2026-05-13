import shutil
from config.settings import PROCESSED_DIR

def export_tableau():
    shutil.copy(
        PROCESSED_DIR / "enriched_features.csv",
        PROCESSED_DIR / "tableau_ready_export.csv"
    )
