import os
import pandas as pd
import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from .preprocess import clean_text

# Get the outer project directory (aisagejob/aisagejob)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Full path to CSV in project root data folder
DATA_PATH = os.path.join(BASE_DIR, "data", "fake_job_postings.csv")

# Full path to trained model
MODEL_PATH = os.path.join(BASE_DIR, "detector", "ml", "scam_classifier.pkl")

# Load dataset
df = pd.read_csv(DATA_PATH)
df["text"] = df["description"].fillna("").apply(clean_text)

X = df["text"]
y = df["fraudulent"]

# Load trained model
model = joblib.load(MODEL_PATH)

# Predictions
y_pred = model.predict(X)

# Metrics
accuracy = accuracy_score(y, y_pred)
report = classification_report(y, y_pred, output_dict=True)
cm = confusion_matrix(y, y_pred)

def get_metrics():
    return {
        "accuracy": round(accuracy * 100, 2),
        "precision": round(report["1"]["precision"] * 100, 2),
        "recall": round(report["1"]["recall"] * 100, 2),
        "f1": round(report["1"]["f1-score"] * 100, 2),
        "confusion_matrix": cm.tolist()
    }
