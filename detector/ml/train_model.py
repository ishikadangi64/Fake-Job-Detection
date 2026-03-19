import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from predict import MODEL_PATH
from preprocess import clean_text

from sklearn.model_selection import train_test_split



# Load dataset
df = pd.read_csv("../../data/fake_job_postings.csv")

df["text"] = df["description"].fillna("").apply(clean_text)
X = df["text"]
y = df["fraudulent"]

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=5000)),
    ("clf", LogisticRegression(max_iter=1000))
])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

pipeline.fit(X_train, y_train)

#pipeline.fit(X, y)

#joblib.dump(pipeline, "scam_classifier.pkl")
joblib.dump(pipeline, MODEL_PATH)
print("✅ Model trained and saved successfully")
