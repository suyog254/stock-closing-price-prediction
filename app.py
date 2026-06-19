from flask import Flask, render_template, request
import pickle
import numpy as np
from datetime import datetime

app = Flask(__name__)

# Load trained model
model = pickle.load(open("stock_model.pkl", "rb"))

# In-memory session log (resets on server restart — fine for a demo dashboard)
history = []


@app.route("/")
def home():
    return render_template("index.html", history=history)


@app.route("/predict", methods=["POST"])
def predict():
    open_price = float(request.form["open"])
    high = float(request.form["high"])
    low = float(request.form["low"])
    volume = float(request.form["volume"])

    features = np.array([[open_price, high, low, volume]])
    prediction = float(model.predict(features)[0])

    change = prediction - open_price
    change_pct = (change / open_price) * 100 if open_price else 0
    direction = "up" if change >= 0 else "down"

    result = {
        "open": open_price,
        "high": high,
        "low": low,
        "volume": volume,
        "prediction": round(prediction, 2),
        "change": round(change, 2),
        "change_pct": round(change_pct, 2),
        "direction": direction,
        "time": datetime.now().strftime("%H:%M:%S"),
    }

    history.insert(0, result)
    del history[10:]  # keep last 10 only

    return render_template("index.html", result=result, history=history)


if __name__ == "__main__":
    app.run(debug=True)
