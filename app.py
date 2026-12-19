"""Flask web application for the ANA 680 classification exercise."""
import pickle
from pathlib import Path

import pandas as pd
from flask import Flask, jsonify, render_template, request

from schema import FEATURES

ROOT = Path(__file__).resolve().parent
app = Flask(__name__)

# Only deserialize the trusted artifact shipped with this repository.
with (ROOT / "model" / "breast_cancer_model.pkl").open("rb") as file:
    model = pickle.load(file)

@app.route("/", methods=["GET", "POST"])
def index():
    values = {}
    prediction = None
    error = None
    if request.method == "POST":
        values = {feature: request.form.get(feature, "") for feature in FEATURES}
        try:
            inputs = [int(values[feature]) for feature in FEATURES]
            if not all(1 <= value <= 10 for value in inputs):
                raise ValueError
        except (ValueError, TypeError):
            error = "Enter a whole number from 1 to 10 for every measurement."
            return render_template("index.html", features=FEATURES, values=values,
                                   prediction=None, error=error), 400

        # Keep the same feature names and order used during training.
        sample = pd.DataFrame([inputs], columns=FEATURES)
        predicted = int(model.predict(sample)[0])
        # XGBoost uses 0/1 internally; restore original UCI labels 2/4.
        prediction = "Benign (class 2)" if predicted == 0 else "Malignant (class 4)"

    return render_template("index.html", features=FEATURES, values=values,
                           prediction=prediction, error=error)

@app.get("/health")
def health():
    return jsonify(status="ok", model="XGBoost")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
