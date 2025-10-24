from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np
import pandas as pd

app = Flask(__name__)
model = joblib.load('outbreak_model.pkl')  # Load the trained model

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    features = pd.DataFrame([[data['temperature'], data['humidity'], data['population_density'], data['vaccination_rate'], data['historical_cases']]], columns=['temperature', 'humidity', 'population_density', 'vaccination_rate', 'historical_cases'])
    prediction = model.predict(features)[0]
    result = "High Risk of Outbreak" if prediction == 1 else "Low Risk of Outbreak"
    return jsonify({'prediction': result})

if __name__ == '__main__':
    app.run(debug=True)