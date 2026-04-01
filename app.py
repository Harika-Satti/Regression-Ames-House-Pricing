from flask import Flask, render_template, request
import pickle
import pandas as pd
import os

app = Flask(__name__)

# Load model safely
model = pickle.load(open("best_house_price_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Collect inputs
        input_data = {}
        for key in request.form:
            input_data[key] = request.form[key]

        # Convert to DataFrame
        df = pd.DataFrame([input_data])

        # Convert numeric columns
        df = df.apply(pd.to_numeric, errors="coerce")

        # Fill missing values if any (important for deployment stability)
        df = df.fillna(0)

        # Prediction
        prediction = model.predict(df)[0]

        return render_template(
            "index.html",
            prediction_text=f"{round(prediction, 2)}"
        )

    except Exception as e:
        return f"Error: {str(e)}"

# ✅ IMPORTANT for Render
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)