"""
app.py
------
Flask web application that serves the trained Food Waste Prediction model.

The loaded pipeline (preprocessor + model) handles all encoding and scaling
automatically — no manual feature transformation needed here.

Endpoints:
  GET  /          -> Health check / welcome message
  POST /predict   -> Accepts JSON, returns predicted food waste in kg

Usage:
    python app.py

Example curl request:
    curl -X POST http://127.0.0.1:5000/predict \
         -H "Content-Type: application/json" \
         -d '{
               "Number_of_Customers": 300,
               "Food_Prepared_kg": 150.0,
               "Food_Category": "Buffet",
               "Day_of_Week": "Saturday",
               "Holiday_Event": 0,
               "Previous_Food_Waste_kg": 25.0,
               "Temperature_C": 22.0
             }'

Note: Food_Consumed_kg is intentionally excluded — it is not known before
food preparation and was not used during training.
"""

import os
import joblib
import pandas as pd
from flask import Flask, request, jsonify, render_template

# ── Paths ────────────────────────────────────────────────────────────────────
MODEL_PATH = os.path.join("models", "best_pipeline.pkl")

# ── Load pipeline on startup ─────────────────────────────────────────────────
app = Flask(__name__)

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"Pipeline not found at '{MODEL_PATH}'. Run train_model.py first."
    )

pipeline = joblib.load(MODEL_PATH)

# Must match EXACTLY the features used in train_model.py (same order)
FEATURES = [
    "Number_of_Customers",
    "Food_Prepared_kg",
    "Previous_Food_Waste_kg",
    "Temperature_C",
    "Holiday_Event",
    "Food_Category",
    "Day_of_Week",
]

# ── Routes ───────────────────────────────────────────────────────────────────

@app.route("/", methods=["GET"])
def home():
    """Serve the HTML dashboard."""
    return render_template("index.html")


@app.route("/api/status", methods=["GET"])
def api_status():
    """JSON health-check endpoint (preserves original API behaviour)."""
    return jsonify({
        "status": "ok",
        "message": "Food Waste Prediction API is running.",
        "usage": "POST /predict with JSON body containing the required feature fields.",
        "required_fields": FEATURES
    })


@app.route("/predict", methods=["POST"])
def predict():
    """
    Accepts a JSON object with the 7 required features and returns
    the predicted food waste in kilograms.

    The sklearn Pipeline handles all preprocessing (imputation, scaling,
    one-hot encoding) automatically before calling model.predict().
    """
    data = request.get_json(force=True)

    # Validate that all required fields are present
    missing_fields = [f for f in FEATURES if f not in data]
    if missing_fields:
        return jsonify({"error": f"Missing fields: {missing_fields}"}), 400

    # Build a single-row DataFrame in the correct column order.
    # Using a DataFrame (not a plain list) ensures the pipeline's
    # ColumnTransformer can reference columns by name correctly.
    input_df = pd.DataFrame([{f: data[f] for f in FEATURES}])

    prediction = pipeline.predict(input_df)[0]

    return jsonify({
        "predicted_food_waste_kg": round(float(prediction), 4)
    })


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # debug=False and use_reloader=False prevent Werkzeug from spawning a
    # background watcher thread, which raises ValueError: "signal only works
    # in main thread of the main interpreter" when Flask is started from
    # inside another thread or certain runtime environments.
    app.run(debug=False, use_reloader=False, host="0.0.0.0", port=5000)
