import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity
from ..features.text_features import load_vectorizer, clean_text

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
JOBS_CSV_PATH = PROJECT_ROOT / "data" / "processed" / "jobs_clean.csv"

# Global memory cache for fast lookups
_jobs_df = None
_jobs_tfidf_matrix = None

def load_jobs_data():
    """Loads and caches the cleaned job postings DataFrame."""
    global _jobs_df
    if _jobs_df is None:
        if not JOBS_CSV_PATH.exists():
            raise FileNotFoundError(f"Cleaned jobs database not found at {JOBS_CSV_PATH}")
        _jobs_df = pd.read_csv(JOBS_CSV_PATH)
        # Fill missing values
        _jobs_df = _jobs_df.fillna("")
    return _jobs_df

def get_jobs_tfidf_matrix(vectorizer):
    """
    Computes and caches the TF-IDF matrix for all job postings.
    Uses enhanced text combination for better matching.
    """
    global _jobs_tfidf_matrix
    if _jobs_tfidf_matrix is None:
        df = load_jobs_data()
        
        # Enhanced text combination with weighted fields
        combined_texts = []
        for _, row in df.iterrows():
            # Give more weight to title and skills for better matching
            job_str = (
                f"{row['title']} {row['title']} "  # Title repeated for emphasis
                f"{row['skills']} {row['skills']} "  # Skills repeated for emphasis
                f"{row['industry']} "
                f"{row['experience']} "
                f"{row['education']}"
            )
            # Clean combined job text to match training preprocessing
            combined_texts.append(clean_text(job_str))
            
        # Vectorize all job postings (this runs once and caches in memory)
        _jobs_tfidf_matrix = vectorizer.transform(combined_texts)
        
    return _jobs_tfidf_matrix

def get_job_recommendations(resume_text: str, top_n: int = 5):
    """
    Finds the top N matching jobs for a given resume text.
    
    Args:
        resume_text: Raw text of the resume.
        top_n: Number of recommendations to return.
        
    Returns:
        List of dicts representing job details and their match similarity scores.
    """
    vectorizer = load_vectorizer()
    df = load_jobs_data()
    jobs_matrix = get_jobs_tfidf_matrix(vectorizer)
    
    # Preprocess and vectorize the input resume
    cleaned_resume = clean_text(resume_text)
    resume_vector = vectorizer.transform([cleaned_resume])
    
    # Compute Cosine Similarity between resume and all job postings
    similarities = cosine_similarity(resume_vector, jobs_matrix)[0]
    
    # Get top N indices sorted descending
    top_indices = np.argsort(similarities)[::-1][:top_n]
    
    recommendations = []
    for idx in top_indices:
        sim_score = float(similarities[idx])
        # Retrieve job details from DataFrame
        job_row = df.iloc[idx].to_dict()
        # Add index-based ID for database lookup and similarity score
        job_row["job_index_id"] = int(idx)
        job_row["similarity_score"] = sim_score
        recommendations.append(job_row)
        
    return recommendations
