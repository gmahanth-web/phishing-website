from flask import Flask, render_template, request
import joblib
import pandas as pd
from feature_extractor import extract_features

app = Flask(__name__)

# 🔴 VERY IMPORTANT: load URL-based model
model = joblib.load("url_phishing_model.pkl")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    url = request.form.get('url')

    if not url:
        return render_template('index.html', prediction="Please enter a URL")

    # Extract features
    features = extract_features(url)

    # Convert to DataFrame
    df = pd.DataFrame([features])

    # 🔍 DEBUG PRINT (temporarily)
    print("Extracted features:")
    print(df)

    # Ensure correct column order
    df = df[model.feature_names_in_]

    # Predict
    prediction = model.predict(df)[0]

    result = "Legitimate Website 🟢" if prediction == 1 else "Phishing Website 🔴"

    return render_template('index.html', prediction=result)

if __name__ == '__main__':
    app.run(debug=True)
