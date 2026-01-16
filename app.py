from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# Load model & scaler
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

FEATURES = [
    "machine_status",
    "maintenance_required",
    "downtime_risk",
    "anomaly_flag",
    "machine_id",
    "energy_consumption",
    "temperature",
    "humidity",
    "vibration",
    "pressure",
    "predicted_remaining_life"
]

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        values = []
        for feature in FEATURES:
            val = request.form.get(feature)
            if val is None or val.strip() == "":
                raise ValueError(f"Missing value: {feature}")
            values.append(float(val))

        X = np.array(values).reshape(1, -1)
        X_scaled = scaler.transform(X)

        raw_pred = model.predict(X_scaled)[0]

        FAILURE_LABELS = {
            1: "Electrical Fault",
            2: "Pressure Drop",
            3: "Overheating",
            4: "Vibration Issue",
            5: "Normal"
        }

        prediction = FAILURE_LABELS.get(raw_pred, "Unknown Failure")

        return render_template(
            "index.html",
            prediction=prediction
        )

    except Exception as e:
        return render_template(
            "index.html",
            error=str(e)
        )


if __name__ == "__main__":
    app.run(debug=True)
