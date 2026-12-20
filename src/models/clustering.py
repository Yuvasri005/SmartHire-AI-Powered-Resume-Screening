import joblib
import json
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.cluster import KMeans
from ..features.text_features import load_vectorizer
from .recommender import load_jobs_data, get_jobs_tfidf_matrix

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "clustering_model.pkl"
LABELS_PATH = PROJECT_ROOT / "models" / "cluster_names.json"

# Caches
_kmeans_model = None
_cluster_names = None

def train_and_save_clustering():
    """Fits a KMeans model on job postings and dynamically assigns domain names to clusters."""
    print("Clustering Model: Initializing unsupervised K-Means training on job corpus...")
    vectorizer = load_vectorizer()
    df = load_jobs_data()
    jobs_matrix = get_jobs_tfidf_matrix(vectorizer)
    
    # 1. Fit KMeans with K=8
    kmeans = KMeans(n_clusters=8, random_state=42, n_init=5)
    cluster_labels = kmeans.fit_predict(jobs_matrix)
    
    # Add temporary column to assign labels
    df["temp_cluster"] = cluster_labels
    
    # 2. Assign dynamic labels based on the most common titles/industries in each cluster
    cluster_names = {}
    for c in range(8):
        cluster_jobs = df[df["temp_cluster"] == c]
        
        # Find top industries and titles
        top_industries = cluster_jobs["industry"].value_counts().index.tolist()
        top_titles = cluster_jobs["title"].value_counts().index.tolist()
        
        primary_ind = top_industries[0] if top_industries else "General"
        primary_title = top_titles[0] if top_titles else "Professional"
        
        # Map cluster to an intuitive domain name
        if "information technology" in primary_ind.lower() or "tech" in primary_ind.lower() or "developer" in primary_title.lower() or "software" in primary_title.lower():
            domain_name = "Tech & Software Development"
        elif "finance" in primary_ind.lower() or "banking" in primary_ind.lower() or "accountant" in primary_title.lower():
            domain_name = "Finance & Accounting"
        elif "healthcare" in primary_ind.lower() or "medical" in primary_ind.lower():
            domain_name = "Healthcare & Medicine"
        elif "hr" in primary_title.lower() or "human resources" in primary_ind.lower() or "recruiting" in primary_title.lower():
            domain_name = "Human Resources & Recruiting"
        elif "aviation" in primary_ind.lower() or "pilot" in primary_title.lower():
            domain_name = "Aviation & Operations"
        elif "construction" in primary_ind.lower() or "engineering" in primary_ind.lower():
            domain_name = "Engineering & Construction"
        elif "sales" in primary_title.lower() or "marketing" in primary_ind.lower():
            domain_name = "Sales & Marketing"
        else:
            domain_name = f"Business & {primary_title} Cluster"
            
        cluster_names[str(c)] = domain_name
        print(f"  Cluster {c} mapped to -> '{domain_name}' (Top industry: {primary_ind}, Top title: {primary_title})")
        
    # 3. Save files
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(kmeans, MODEL_PATH)
    with open(LABELS_PATH, "w", encoding="utf-8") as f:
        json.dump(cluster_names, f, indent=4)
        
    print(f"[OK] Saved KMeans model to {MODEL_PATH}")
    print(f"[OK] Saved Cluster mappings to {LABELS_PATH}")
    
    return kmeans, cluster_names

def load_clustering_model():
    """Loads and caches the KMeans clustering model and domain mapping."""
    global _kmeans_model, _cluster_names
    if _kmeans_model is None or _cluster_names is None:
        if not MODEL_PATH.exists() or not LABELS_PATH.exists():
            # Automatically train model if files do not exist
            _kmeans_model, _cluster_names = train_and_save_clustering()
        else:
            _kmeans_model = joblib.load(MODEL_PATH)
            with open(LABELS_PATH, "r", encoding="utf-8") as f:
                _cluster_names = json.load(f)
    return _kmeans_model, _cluster_names

def get_job_cluster_name(job_tfidf_vector) -> str:
    """
    Predicts the cluster of a single job vector and returns its mapped domain name.
    
    Args:
        job_tfidf_vector: TF-IDF vector representing a job posting.
        
    Returns:
        The mapped cluster name string.
    """
    kmeans, names = load_clustering_model()
    # Predict cluster index
    cluster_idx = kmeans.predict(job_tfidf_vector)[0]
    return names.get(str(cluster_idx), "General Business")
