# Phishing Email Detector

An AI-powered web application designed to detect phishing emails using Machine Learning and Natural Language Processing (NLP). This project features a Flask backend and a modern, responsive web interface.

## 🚀 Features

- **Real-time Analysis:** Paste email subject, body, and URLs to get an instant phishing score.
- **Explainable AI:** Highlights suspicious tokens and provides an explanation for the prediction.
- **Detailed Dashboard:** Displays metrics such as suspicious character count and non-genuine score.
- **Machine Learning Backend:** Uses TF-IDF and Random Forest for high-accuracy detection.

## 🛠️ Technology Stack

- **Backend:** Python, Flask, Scikit-learn, Pandas, NLTK
- **Frontend:** HTML5, CSS3 (Vanilla), JavaScript (ES6+)
- **Model:** TF-IDF Vectorization + Random Forest Classifier

## 📋 Prerequisites

- Python 3.8+
- pip (Python package manager)

## ⚙️ Installation & Setup

1. **Clone the repository or navigate to the project directory:**
   ```bash
   cd "D:/AI Project"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r Requirements.txt
   ```

3. **Train the Model:**
   Before running the application, you need to train the machine learning model using the provided dataset.
   ```bash
   python train_model.py
   ```
   This will generate a `phishing_model.joblib` file in the `models/` directory.

4. **Run the Application:**
   ```bash
   python app.py
   ```

5. **Access the Web Interface:**
   Open your browser and navigate to `http://127.0.0.1:5000`.

## 📂 Project Structure

- `app.py`: Main Flask application and API.
- `train_model.py`: Script to train the ML model.
- `backend_feature_extractor.py`: Utility for extracting features from email text.
- `Datasets/`: Contains the raw training data.
- `Project Files/`: Frontend assets (HTML, CSS, JS).
- `models/`: Directory where the trained model is stored.

## 🛡️ License

This project is built for educational and research purposes in the field of Cybersecurity and AI.
