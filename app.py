from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import joblib
import os

app = Flask(__name__, static_folder='Project Files', static_url_path='')
CORS(app) # Enable CORS for all routes

MODEL_PATH = "models/phishing_model.joblib"
try:
    model_pipeline = joblib.load(MODEL_PATH)
    print("Model loaded successfully.")
except Exception as e:
    model_pipeline = None
    print(f"Warning: {MODEL_PATH} not found. Did you run train_model.py?")

@app.route('/')
def home():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if not model_pipeline:
        return jsonify({"error": "Model not trained yet. Please run python train_model.py first."}), 500
        
    data = request.json
    text = data.get('text', '')
    
    if not text.strip():
        return jsonify({"error": "No text provided"}), 400
        
    # Predict Probability
    prob = model_pipeline.predict_proba([text])[0]
    score = prob[1] # Probability of phishing (label 1)
    label = "phishing" if score > 0.5 else "legitimate"
    
    # Simple extraction of suspicious keywords for explanation
    tfidf = model_pipeline.named_steps['tfidf']
    clf = model_pipeline.named_steps['clf']
    
    feature_names = tfidf.get_feature_names_out()
    transformed = tfidf.transform([text])
    
    # Find words present in text that have high importance
    present_indices = transformed.nonzero()[1]
    word_importances = [(feature_names[i], clf.feature_importances_[i]) for i in present_indices]
    word_importances.sort(key=lambda x: x[1], reverse=True)
    
    suspicious_tokens = [w[0] for w in word_importances[:5] if w[1] > 0.0]
    
    explanation = f"Model is {score*100:.1f}% confident this is a {label} email."
    if suspicious_tokens and label == "phishing":
        explanation += " Key influential tokens driving this decision: " + ", ".join(suspicious_tokens)

    return jsonify({
        "label": label,
        "score": float(score),
        "suspiciousTokens": suspicious_tokens,
        "explanation": explanation
    })

if __name__ == '__main__':
    print("Starting Flask Server! Access the UI at http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
