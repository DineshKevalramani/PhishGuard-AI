import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
import joblib
import os

print("--- Starting Training Phase ---")
print("Loading dataset...")
df = pd.read_csv("Datasets/phishing_legit_dataset_KD_10000.csv")

X = df["text"].fillna("")
y = df["label"]

print("Training model (TF-IDF + Random Forest)...")
pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(max_features=5000, stop_words='english')),
    ('clf', RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1))
])

pipeline.fit(X, y)

print("Evaluating...")
accuracy = pipeline.score(X, y)
print(f"Training Accuracy: {accuracy:.4f}")

os.makedirs("models", exist_ok=True)
model_path = "models/phishing_model.joblib"
print(f"Saving model to {model_path}...")
joblib.dump(pipeline, model_path)

print("Done! You can now run app.py")
