from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    rainfall = float(request.form['rainfall'])
    temperature = float(request.form['temperature'])
    population = float(request.form['population'])
    historical = float(request.form['historical'])

    # Simple prediction logic
    if rainfall > 150 or historical >= 1:
        result = "High Flood Risk"
    else:
        result = "Low Flood Risk"

    return render_template("index.html", prediction_text=result)

if __name__ == "__main__":
    app.run(debug=True)