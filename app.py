"""Flask web application and JSON API for StudentSuccess Predictor."""
from functools import lru_cache
from pathlib import Path
import os

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request

BASE = Path(__file__).resolve().parent
MODEL_PATH = BASE / "student_model.pkl"
FEATURES = ["age", "studytime", "failures", "absences", "famsup", "internet"]
NUMERIC_LIMITS = {
    "age": (15, 22),
    "studytime": (1, 4),
    "failures": (0, 3),
    "absences": (0, 93),
}
LABELS = {
    "age": "Student age",
    "studytime": "Weekly study time",
    "failures": "Past class failures",
    "absences": "School absences",
    "famsup": "Family support",
    "internet": "Internet access",
}
STUDY_LABELS = {
    1: "Less than 2 hours",
    2: "2–5 hours",
    3: "5–10 hours",
    4: "More than 10 hours",
}

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # 16 KB is more than enough for this form/API.


@lru_cache(maxsize=1)
def load_model():
    """Load the trained pipeline once per application process."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError("The trained model is missing. Run: python train_model.py")
    return joblib.load(MODEL_PATH)


def validate_payload(raw):
    """Validate form/JSON values and return model-ready values."""
    values = {}
    for key, (low, high) in NUMERIC_LIMITS.items():
        value = str(raw.get(key, "")).strip()
        if not value:
            raise ValueError(f"{LABELS[key]} is required.")
        if not value.isdigit():
            raise ValueError(f"{LABELS[key]} must be a whole number.")
        number = int(value)
        if not low <= number <= high:
            raise ValueError(f"{LABELS[key]} must be between {low} and {high}.")
        values[key] = number

    for key in ["famsup", "internet"]:
        value = str(raw.get(key, "")).strip().lower()
        if value not in ["yes", "no"]:
            raise ValueError(f"Please select Yes or No for {LABELS[key]}.")
        values[key] = value
    return values


def make_prediction(values):
    model = load_model()
    sample = pd.DataFrame([[values[column] for column in FEATURES]], columns=FEATURES)
    prediction = int(model.predict(sample)[0])
    pass_probability = float(model.predict_proba(sample)[0][1] * 100)
    display_values = {
        "Student age": f"{values['age']} years",
        "Weekly study time": STUDY_LABELS[values["studytime"]],
        "Past class failures": str(values["failures"]),
        "School absences": str(values["absences"]),
        "Family support": values["famsup"].title(),
        "Internet access": values["internet"].title(),
    }
    return {
        "prediction": prediction,
        "prediction_label": "Pass" if prediction == 1 else "Fail",
        "status": "Likely to Pass" if prediction == 1 else "May Need Support",
        "probability": round(pass_probability, 1),
        "display_values": display_values,
        "message": (
            "The model predicts the Pass class based on the submitted indicators. "
            "This is an estimate, not a guarantee."
            if prediction == 1 else
            "The model predicts the Fail class. Consider reviewing the student's "
            "circumstances and available support. This is an estimate, not a guarantee."
        ),
    }


def render_home(values=None, error=None, status=200):
    return render_template("index.html", values=values or {}, error=error), status


@app.get("/")
def home():
    return render_home()


@app.post("/predict")
def predict():
    raw = {key: request.form.get(key, "").strip() for key in FEATURES}
    try:
        values = validate_payload(raw)
        result = make_prediction(values)
        return render_template(
            "result.html",
            status=result["status"],
            status_class="success" if result["prediction"] == 1 else "risk",
            message=result["message"],
            probability=result["probability"],
            prediction_label=result["prediction_label"],
            display_values=result["display_values"],
        )
    except ValueError as exc:
        return render_home(raw, str(exc), 400)
    except FileNotFoundError as exc:
        app.logger.error("Prediction unavailable: %s", exc)
        return render_home(raw, "The prediction model is not ready. Please contact the project administrator.", 503)
    except Exception:
        app.logger.exception("Unexpected error while generating a prediction")
        return render_home(raw, "Something went wrong while generating the prediction. Please try again.", 500)


@app.post("/api/predict")
def api_predict():
    """JSON API: POST the six feature fields and receive a prediction."""
    if not request.is_json:
        return jsonify({"error": "Content-Type must be application/json."}), 415
    raw = request.get_json(silent=True)
    if not isinstance(raw, dict):
        return jsonify({"error": "Request body must be a JSON object."}), 400
    try:
        values = validate_payload(raw)
        result = make_prediction(values)
        return jsonify({
            "prediction": result["prediction_label"],
            "pass_probability_percent": result["probability"],
            "explanation": result["message"],
            "submitted_indicators": values,
            "disclaimer": "Educational estimate only; not a guarantee or a sole basis for academic decisions.",
        }), 200
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except FileNotFoundError:
        return jsonify({"error": "Prediction model is not ready."}), 503
    except Exception:
        app.logger.exception("Unexpected API prediction error")
        return jsonify({"error": "Prediction service encountered an unexpected error."}), 500


@app.get("/health")
def health():
    try:
        load_model()
        ready = True
    except Exception:
        app.logger.exception("Health check: model is not ready")
        ready = False
    return jsonify({"status": "ok" if ready else "degraded", "model_ready": ready}), (200 if ready else 503)


@app.errorhandler(413)
def request_too_large(_error):
    if request.path.startswith("/api/"):
        return jsonify({"error": "Request body is too large."}), 413
    return render_home(error="Submitted data is too large. Please check the form.", status=413)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
