"""Segmentation and propensity model."""
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, classification_report
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from config.settings import PROCESSED_DIR

def build_models():
    df = pd.read_csv(PROCESSED_DIR / "features.csv")
    X = df[["spend", "txns", "avg_basket", "mom_delta"]].fillna(0)
    scaled = StandardScaler().fit_transform(X)

    km = KMeans(n_clusters=4, random_state=42, n_init=10)
    df["cluster"] = km.fit_predict(scaled)
    sil = silhouette_score(scaled, df["cluster"])

    df["target"] = (df["mom_delta"] > 0.1).astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, df["target"], test_size=0.2, random_state=42
    )
    model = XGBClassifier(
        n_estimators=50, max_depth=3, learning_rate=0.1,
        eval_metric="logloss"
    )
    model.fit(X_train, y_train)
    df["propensity_score"] = model.predict_proba(X)[:, 1]

    df.to_csv(PROCESSED_DIR / "enriched_features.csv", index=False)
    report = classification_report(y_test, model.predict(X_test), output_dict=False)
    return {"silhouette_score": sil, "classification_report": report}
