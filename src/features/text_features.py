import re
import joblib
from pathlib import Path

MODELS_DIR = Path(__file__).resolve().parent.parent.parent / "models"

_vectorizer = None

def clean_text(text):
    text = str(text).lower()
    # Remove URLs
    text = re.sub(r"http\S+", " ", text)
    # Keep only letters
    text = re.sub(r"[^a-zA-Z ]", " ", text)
    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()
    return text

def load_vectorizer():
    global _vectorizer
    if _vectorizer is None:
        _vectorizer = joblib.load(MODELS_DIR / "tfidf_vectorizer.pkl")
    return _vectorizer