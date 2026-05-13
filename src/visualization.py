"""Create EDA visualizations."""
import pandas as pd
import matplotlib.pyplot as plt
from config.settings import PROCESSED_DIR, OUTPUT_DIR

def create_visualizations():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(PROCESSED_DIR / "enriched_features.csv")
    for col in ["spend", "txns", "avg_basket", "mom_delta"]:
        plt.figure()
        df[col].hist()
        plt.title(col)
        plt.savefig(OUTPUT_DIR / f"{col}.png")
        plt.close()
