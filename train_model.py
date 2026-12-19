"""Retrain the best classifier from Module 1 and serialize it."""
import json
import pickle
from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
import xgboost
import sklearn

from schema import FEATURES

ROOT = Path(__file__).resolve().parent
MODEL_DIR = ROOT / "model"

def main():
    # The source file has no header: sample ID, nine measurements, class.
    data = pd.read_csv(ROOT / "data" / "Breast_Cancer_Data.csv",
                       header=None, na_values="?")
    data.columns = ["Sample ID", *FEATURES, "Class"]
    clean = data.dropna().reset_index(drop=True)
    X = clean[FEATURES].astype(int)
    y = clean["Class"].astype(int)
    # Repeat the previous assignment's split and XGBoost settings.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    model = XGBClassifier(random_state=42, eval_metric="logloss", n_jobs=1)
    model.fit(X_train, y_train.map({2: 0, 4: 1}))
    predicted = pd.Series(model.predict(X_test)).map({0: 2, 1: 4})
    matrix = confusion_matrix(y_test, predicted, labels=[2, 4])
    accuracy = accuracy_score(y_test, predicted)
    metrics = {
        "algorithm": "XGBoost",
        "total_records": len(data),
        "complete_records": len(clean),
        "removed_incomplete_records": len(data) - len(clean),
        "training_records": len(X_train),
        "test_records": len(X_test),
        "accuracy": accuracy,
        "confusion_matrix": matrix.tolist(),
        "labels": [2, 4],
        "features": FEATURES,
        "random_state": 42,
        "xgboost_version": xgboost.__version__,
        "scikit_learn_version": sklearn.__version__,
        "limitation": "Row-level split includes repeated sample IDs and duplicate records across sets."
    }
    MODEL_DIR.mkdir(exist_ok=True)
    # Load only this trusted, locally generated pickle in the application.
    with (MODEL_DIR / "breast_cancer_model.pkl").open("wb") as output:
        pickle.dump(model, output, protocol=pickle.HIGHEST_PROTOCOL)
    (MODEL_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    print(f"Training: {len(X_train)} | Testing: {len(X_test)}")
    print(f"Accuracy: {accuracy:.2%}")
    print("Confusion matrix (labels 2, 4):")
    print(matrix)
    print("Saved: model/breast_cancer_model.pkl")

if __name__ == "__main__":
    main()
