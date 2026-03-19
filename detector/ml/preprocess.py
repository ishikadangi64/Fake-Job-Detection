import re
import nltk
from nltk.corpus import stopwords

# Download stopwords if not present
try:
    nltk.data.find("corpora/stopwords")
except LookupError:
    nltk.download("stopwords")

STOP = set(stopwords.words('english'))

def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r"http\S+|[^a-z\s]", "", text)
    return " ".join(w for w in text.split() if w not in STOP)
