import joblib, os
from .preprocess import clean_text

#MODEL_PATH = os.path.join(os.path.dirname(__file__), "scam_classifier.pkl")
MODEL_PATH = os.path.join(os.path.dirname(__file__), "scam_classifier.pkl")

model = None
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)

def predict_job(text):
    if model is None:
        return "MODEL NOT READY", 0
    text = clean_text(text)
    prob = model.predict_proba([text])[0][1]
    return ("FAKE" if prob > 0.5 else "REAL"), round(prob*100, 2)
