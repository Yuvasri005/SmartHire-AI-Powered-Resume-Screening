import re
import joblib
from pathlib import Path
from ..features.text_features import load_vectorizer

MODELS_DIR = Path(__file__).resolve().parent.parent.parent / "models"

def clean_text(text):
    """
    Enhanced text cleaning function.
    Falls back to simple cleaning if advanced preprocessor is not available.
    """
    text = str(text).lower()
    # Remove URLs
    text = re.sub(r"http\S+", " ", text)
    # Remove email addresses
    text = re.sub(r"\S*@\S*\s?", " ", text)
    # Remove phone numbers
    text = re.sub(r"\d{3}[-.]?\d{3}[-.]?\d{4}", " ", text)
    # Keep only letters and numbers
    text = re.sub(r"[^a-zA-Z0-9 ]", " ", text)
    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()
    return text

_classifier = None
_preprocessor = None

def load_classifier():
    global _classifier
    if _classifier is None:
        _classifier = joblib.load(MODELS_DIR / "classifier.pkl")
    return _classifier

def load_preprocessor():
    """
    Load advanced preprocessor if available, otherwise return None.
    This maintains backward compatibility with older models.
    """
    global _preprocessor
    if _preprocessor is None:
        try:
            _preprocessor = joblib.load(MODELS_DIR / "text_preprocessor.pkl")
        except (FileNotFoundError, Exception):
            _preprocessor = None
    return _preprocessor

def predict_category(resume_text):
    """
    Predict job category from resume text.
    Uses advanced preprocessing if available, otherwise falls back to simple cleaning.
    Maintains backward compatibility with existing API.
    """
    vectorizer = load_vectorizer()
    model = load_classifier()
    
    # Try to use advanced preprocessor if available
    preprocessor = load_preprocessor()
    if preprocessor is not None:
        try:
            cleaned_text = preprocessor.preprocess(resume_text)
        except Exception:
            # Fall back to simple cleaning if advanced preprocessor fails
            cleaned_text = clean_text(resume_text)
    else:
        # Use simple cleaning
        cleaned_text = clean_text(resume_text)
    
    X = vectorizer.transform([cleaned_text])
    prediction = model.predict(X)
    
    return prediction[0]