# =========================
# app.py
# =========================

from flask import Flask, render_template, request
import joblib
from feature import FeatureExtraction

app = Flask(__name__)

# Load Model
model = joblib.load("model.pkl")


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():

    url = request.form['url']

    # Extract Features
    obj = FeatureExtraction(url)
    features = obj.getFeaturesList()

    # Predict
    prediction = model.predict([features])[0]

    # Result
    if prediction == 1:

        result = "🟢 SECURE CONNECTION VERIFIED"

    else:

        result = "🔴 THREAT DETECTED : PHISHING ALERT"


    return render_template(
        "index.html",
        prediction_text=result
    )


if __name__ == "__main__":
    app.run(debug=True)