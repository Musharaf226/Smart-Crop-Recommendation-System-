
from flask import Flask, request, render_template
import numpy as np
import pickle
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "model.pkl"), "rb") as f:
    model = pickle.load(f)

with open(os.path.join(BASE_DIR, "minmaxscaler.pkl"), "rb") as f:
    mx = pickle.load(f)

with open(os.path.join(BASE_DIR, "standscaler.pkl"), "rb") as f:
    sc = pickle.load(f)

app = Flask(__name__)

print("SMART CROP RECOMMENDATION SYSTEM")
print("MODEL CLASSES:", model.classes_)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        N = float(request.form["Nitrogen"])
        P = float(request.form["Phosporus"])
        K = float(request.form["Potassium"])
        temp = float(request.form["Temperature"])
        humidity = float(request.form["Humidity"])
        ph = float(request.form["pH"])
        rainfall = float(request.form["Rainfall"])

        input_data = np.array([[
            N, P, K, temp, humidity, ph, rainfall
        ]])

        mx_features = mx.transform(input_data)
        scaled_data = sc.transform(mx_features)

        prediction = model.predict(scaled_data)

        print("RAW PREDICTION:", prediction)

        crop = str(prediction[0]).strip().title()

        print("RECOMMENDED CROP:", crop)

        result = f"{crop} is the best crop to be cultivated right there"

        return render_template("index.html", result=result)

    except Exception as e:
        print("PREDICTION ERROR:", repr(e))
        return render_template(
            "index.html",
            result=f"Prediction Error: {str(e)}"
        )


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
