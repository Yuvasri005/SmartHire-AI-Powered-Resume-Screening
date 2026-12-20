"""
SmartHire Processing Page Module
Professional processing screen with pipeline animation
"""

import streamlit as st
import time
from ui_components import (
    render_custom_css, status_indicator, progress_bar, 
    card, divider
)
from src.parsing.resume_parser import parse_resume
from src.models.classifier import predict_category
from src.models.recommender import get_job_recommendations
from src.models.fit_predictor import get_detailed_fit_score
from src.models.clustering import get_job_cluster_name
from src.features.text_features import load_vectorizer, clean_text
from src.data.db import create_user, save_resume, save_result


def render_processing_page():
    """Render the professional processing page with animation."""
    # Apply custom CSS
    render_custom_css()
    
    st.markdown("# ⚙️ Processing Your Resume")
    st.markdown("Our AI is analyzing your resume. Please wait...")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Get uploaded file from session state
    if 'uploaded_file' not in st.session_state:
        st.error("No file uploaded. Please go back and upload a resume.")
        return
    
    uploaded_file = st.session_state.uploaded_file
    file_extension = st.session_state.file_extension
    filename = st.session_state.filename
    user_name = st.session_state.get('user_name', 'John Doe')
    user_email = st.session_state.get('user_email', 'john.doe@example.com')
    
    # Processing Pipeline
    steps = [
        ("Uploading Resume", "upload"),
        ("Extracting Text", "extract"),
        ("Cleaning Resume", "clean"),
        ("Resume Classification", "classify"),
        ("Finding Similar Jobs", "recommend"),
        ("Calculating Fit Score", "fit"),
        ("Generating Skill Gap", "skills"),
        ("Completed", "complete")
    ]
    
    progress_placeholder = st.empty()
    status_placeholder = st.empty()
    details_placeholder = st.empty()
    
    results = {}
    
    for i, (step_name, step_type) in enumerate(steps):
        progress = ((i + 1) / len(steps)) * 100
        
        with progress_placeholder.container():
            progress_bar(progress, f"Step {i + 1} of {len(steps)}: {step_name}")
        
        with status_placeholder.container():
            status_indicator(step_name, "success" if i < len(steps) - 1 else "warning")
        
        # Simulate processing with actual backend calls
        if step_type == "upload":
            time.sleep(0.5)
            results['filename'] = filename
            
        elif step_type == "extract":
            try:
                raw_text = parse_resume(uploaded_file, file_extension)
                results['raw_text'] = raw_text
                results['char_count'] = len(raw_text)
                with details_placeholder.container():
                    card(f"✓ Extracted {len(raw_text)} characters", "")
            except Exception as e:
                st.error(f"Failed to extract text: {e}")
                return
                
        elif step_type == "clean":
            time.sleep(0.3)
            results['cleaned_text'] = clean_text(results['raw_text'])
            
        elif step_type == "classify":
            try:
                predicted_cat = predict_category(results['raw_text'])
                results['category'] = predicted_cat
                with details_placeholder.container():
                    card(f"✓ Predicted Category: {predicted_cat}", "")
            except Exception as e:
                st.error(f"Classification failed: {e}")
                return
                
        elif step_type == "recommend":
            try:
                raw_recs = get_job_recommendations(results['raw_text'], top_n=5)
                results['raw_recommendations'] = raw_recs
                with details_placeholder.container():
                    card(f"✓ Found {len(raw_recs)} matching jobs", "")
            except Exception as e:
                st.error(f"Job matching failed: {e}")
                return
                
        elif step_type == "fit":
            try:
                vectorizer = load_vectorizer()
                detailed_recs = []
                for job in results['raw_recommendations']:
                    fit_details = get_detailed_fit_score(
                        results['raw_text'], 
                        job, 
                        job["similarity_score"]
                    )
                    
                    job_str = f"{job['title']} {job['industry']} {job['skills']} {job['experience']} {job['education']}"
                    job_vec = vectorizer.transform([clean_text(job_str)])
                    cluster_domain = get_job_cluster_name(job_vec)
                    
                    full_job_details = {**job, **fit_details, "cluster_domain": cluster_domain}
                    detailed_recs.append(full_job_details)
                
                results['detailed_recommendations'] = detailed_recs
                results['top_score'] = max([r['final_score'] for r in detailed_recs]) if detailed_recs else 0
                with details_placeholder.container():
                    card(f"✓ Calculated fit scores for {len(detailed_recs)} jobs", "")
            except Exception as e:
                st.error(f"Fit calculation failed: {e}")
                return
                
        elif step_type == "skills":
            time.sleep(0.3)
            # Skills already calculated in fit step
            with details_placeholder.container():
                card("✓ Generated skill gap analysis", "")
                
        elif step_type == "complete":
            try:
                # Save to database
                user_id = create_user(user_name, user_email)
                resume_id = save_resume(user_id, filename, results['raw_text'])
                save_result(
                    resume_id, 
                    results['category'], 
                    recommendations_data=results['detailed_recommendations']
                )
                results['user_id'] = user_id
                results['resume_id'] = resume_id
            except Exception as e:
                st.warning(f"Database save failed (results still available): {e}")
        
        time.sleep(0.5)  # Small delay for visual effect
    
    # Completion message
    st.markdown("<br>", unsafe_allow_html=True)
    st.success("🎉 Processing Complete!")
    
    # Summary Card
    st.markdown("### 📊 Processing Summary")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Category", results['category'])
    
    with col2:
        st.metric("Jobs Found", len(results['detailed_recommendations']))
    
    with col3:
        st.metric("Top Match", f"{results['top_score']:.1f}%")
    
    with col4:
        st.metric("Characters", results['char_count'])
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Continue button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📊 View Results", use_container_width=True, type="primary"):
            st.session_state.results = results
            st.session_state.current_page = "results"
            st.rerun()
