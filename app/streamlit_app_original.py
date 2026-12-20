import sys
from pathlib import Path

# Add project root to sys.path to allow src package imports
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

import streamlit as st
import json
from src.parsing.resume_parser import parse_resume
from src.models.classifier import predict_category
from src.data.db import init_db, create_user, save_resume, save_result, get_latest_results
from src.models.recommender import get_job_recommendations
from src.models.fit_predictor import get_detailed_fit_score
from src.models.clustering import get_job_cluster_name
from src.features.text_features import load_vectorizer, clean_text

# Set page config
st.set_page_config(
    page_title="SmartHire - AI Resume Screening & Recommendation Engine",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
init_db()

# Premium Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');
    
    /* General body typography */
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Main title layout with gradient */
    .title-gradient {
        background: linear-gradient(135deg, #4F46E5 0%, #06B6D4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 2.8rem;
        margin-bottom: 0.2rem;
        letter-spacing: -0.03em;
    }
    
    .subtitle-text {
        font-size: 1.15rem;
        color: #6B7280;
        margin-bottom: 2rem;
    }
    
    /* Metric Card Styling */
    .metric-card {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.05);
        margin-bottom: 1.5rem;
    }
    
    .metric-label {
        font-size: 0.9rem;
        text-transform: uppercase;
        color: #64748B;
        font-weight: 600;
        letter-spacing: 0.05em;
    }
    
    .metric-value {
        font-size: 1.75rem;
        font-weight: 700;
        color: #1E293B;
        margin-top: 0.25rem;
    }
    
    /* Pill status */
    .pill {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.85rem;
        font-weight: 600;
        background-color: #EEF2F6;
        color: #4F46E5;
        border: 1px solid #D2D6DC;
    }
    
    /* Placeholder Card style */
    .placeholder-card {
        border: 2px dashed #CBD5E1;
        border-radius: 12px;
        padding: 2.5rem;
        text-align: center;
        color: #94A3B8;
        background-color: #FAFAF9;
    }
</style>
""", unsafe_allow_html=True)

# Application Header
st.markdown('<div class="title-gradient">SmartHire AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle-text">Next-Generation AI Resume Screening and Job Recommendation Matching Engine</div>', unsafe_allow_html=True)

# Sidebar setup for Applicant Details
with st.sidebar:
    st.image("https://img.icons8.com/clouds/100/000000/resume.png", width=80)
    st.markdown("### User Profile Context")
    st.info("Please fill in the profile details before uploading your resume to simulate database context mapping.")
    
    user_name = st.text_input("Full Name", value="John Doe", help="Simulate logged-in user or applicant name")
    user_email = st.text_input("Email Address", value="john.doe@example.com", help="Used to map SQL foreign keys")
    
    st.markdown("---")
    st.markdown("**System Metrics**")
    st.markdown("- **Core ML model**: Linear SVM Classifier")
    st.markdown("- **Recommender**: TF-IDF + Cosine Similarity")
    st.markdown("- **Clustering**: Unsupervised KMeans (8 clusters)")
    st.markdown("- **Persistence**: SQLite (smarthire.db)")

# Main Workspace Layout split into Upload and Dashboard History
col1, col2 = st.columns([3, 2])

with col1:
    st.markdown("### 📄 Resume Upload & Screen")
    uploaded_file = st.file_uploader(
        "Upload a Resume (PDF, DOCX, or plain text formats supported)",
        type=["pdf", "docx", "txt"],
        help="Files will be parsed, preprocessed, classified, and persisted."
    )
    
    if uploaded_file is not None:
        filename = uploaded_file.name
        file_extension = Path(filename).suffix
        
        # Step-by-step processing indicators
        with st.status("Processing uploaded resume...", expanded=True) as status:
            # 1. Parse Text
            status.update(label="Extracting raw text from document...", state="running")
            try:
                raw_text = parse_resume(uploaded_file, file_extension)
                st.write(f"✓ Parsed text successfully ({len(raw_text)} characters extracted).")
            except Exception as e:
                status.update(label="Error parsing document", state="error")
                st.error(f"Failed to parse resume: {e}")
                st.stop()
                
            # 2. Run Classification
            status.update(label="Running AI Category Classification...", state="running")
            try:
                predicted_cat = predict_category(raw_text)
                st.write(f"✓ Predicted Category: **{predicted_cat}**")
            except Exception as e:
                status.update(label="Classification failed", state="error")
                st.error(f"Failed to predict category: {e}")
                st.stop()
                
            # 3. Match Job recommendations
            status.update(label="Matching job postings via TF-IDF Similarity...", state="running")
            try:
                raw_recs = get_job_recommendations(raw_text, top_n=5)
                vectorizer = load_vectorizer()
                
                detailed_recs = []
                for job in raw_recs:
                    # Calculate fit details
                    fit_details = get_detailed_fit_score(raw_text, job, job["similarity_score"])
                    
                    # Predict cluster category
                    job_str = f"{job['title']} {job['industry']} {job['skills']} {job['experience']} {job['education']}"
                    job_vec = vectorizer.transform([clean_text(job_str)])
                    cluster_domain = get_job_cluster_name(job_vec)
                    
                    # Combine into a single job match profile
                    full_job_details = {**job, **fit_details, "cluster_domain": cluster_domain}
                    detailed_recs.append(full_job_details)
                st.write("✓ Recommendation scoring and unsupervised clustering complete.")
            except Exception as e:
                status.update(label="Job matching failed", state="error")
                st.error(f"Failed to run matching engine: {e}")
                st.stop()
                
            # 4. Database persistence
            status.update(label="Persisting records to SQLite database...", state="running")
            try:
                # Create user first (returns new or existing user ID)
                user_id = create_user(user_name, user_email)
                # Save resume text
                resume_id = save_resume(user_id, filename, raw_text)
                # Save category prediction and detailed recommendations JSON
                save_result(resume_id, predicted_cat, recommendations_data=detailed_recs)
                st.write("✓ Records saved to SQLite tables (`users`, `resumes`, `results`).")
                status.update(label="Screening complete!", state="complete", expanded=False)
            except Exception as e:
                status.update(label="Database persistence failed", state="error")
                st.error(f"Failed to write to database: {e}")
                st.stop()
        
        # Display results page
        st.success("Screening successfully finished!")
        
        # Results display cards
        st.markdown("#### Screening Results")
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Predicted Match Category</div>
            <div class="metric-value">{predicted_cat}</div>
            <div class="pill" style="margin-top: 0.5rem;">Confidence Rank: High</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Top Job Matches display
        st.markdown("#### 💼 Top Job Matches")
        for rec in detailed_recs:
            score = rec["final_score"]
            label = rec["fit_label"]
            
            # Select colors based on fit label
            if score >= 80:
                color = "#10B981"  # Green
                bg_color = "#ECFDF5"
            elif score >= 60:
                color = "#3B82F6"  # Blue
                bg_color = "#EFF6FF"
            elif score >= 40:
                color = "#F59E0B"  # Orange
                bg_color = "#FFFBEB"
            else:
                color = "#6B7280"  # Gray
                bg_color = "#F9FAFB"
                
            # Render skills pills
            matched_pills = "".join([
                f'<span class="pill" style="background-color: #DEF7EC; color: #03543F; border-color: #BCF0DA; margin-right: 0.25rem; margin-bottom: 0.25rem; font-size: 0.75rem;">{s}</span>'
                for s in rec["matched_skills"]
            ])
            missing_pills = "".join([
                f'<span class="pill" style="background-color: #FDE8E8; color: #9B1C1C; border-color: #FBD5D5; margin-right: 0.25rem; margin-bottom: 0.25rem; font-size: 0.75rem;">{s}</span>'
                for s in rec["missing_skills"]
            ])
            
            st.markdown(f"""
            <div style="background-color: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem; box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.02);">
                <div style="display: flex; justify-content: space-between; align-items: start;">
                    <div>
                        <h4 style="margin: 0; color: #1E293B; font-weight: 700; font-size: 1.15rem;">{rec['title']}</h4>
                        <div style="color: #64748B; font-size: 0.85rem; font-weight: 500; margin-top: 0.2rem;">
                            🏢 {rec['company']} &nbsp;|&nbsp; 📍 {rec['location']} &nbsp;|&nbsp; 🏷️ {rec['industry']}
                        </div>
                        <div style="margin-top: 0.45rem;">
                            <span class="pill" style="background-color: #EEF2F6; color: #4F46E5; border-color: #D2D6DC; font-size: 0.72rem; padding: 0.15rem 0.5rem;">📁 Cluster: {rec['cluster_domain']}</span>
                        </div>
                    </div>
                    <div style="text-align: right;">
                        <span style="background-color: {bg_color}; color: {color}; border: 1px solid {color}44; font-weight: 700; padding: 0.35rem 0.75rem; border-radius: 8px; font-size: 0.9rem;">
                            {score}% Match
                        </span>
                        <div style="color: {color}; font-size: 0.72rem; font-weight: 600; margin-top: 0.35rem;">{label}</div>
                    </div>
                </div>
                
                <hr style="border: 0; border-top: 1px solid #F1F5F9; margin: 0.85rem 0;" />
                
                <div style="display: flex; gap: 2rem; flex-wrap: wrap;">
                    <div style="flex: 1.5; min-width: 250px;">
                        <div style="font-size: 0.75rem; font-weight: 700; color: #94A3B8; text-transform: uppercase; margin-bottom: 0.4rem; letter-spacing: 0.05em;">Skills Analysis</div>
                        <div style="margin-bottom: 0.4rem;">
                            <span style="font-size: 0.78rem; font-weight: 600; color: #475569;">Matched:</span> {matched_pills if matched_pills else '<span style="color: #94A3B8; font-size: 0.78rem; font-style: italic;">None</span>'}
                        </div>
                        <div>
                            <span style="font-size: 0.78rem; font-weight: 600; color: #475569;">Missing:</span> {missing_pills if missing_pills else '<span style="color: #94A3B8; font-size: 0.78rem; font-style: italic;">None</span>'}
                        </div>
                    </div>
                    
                    <div style="flex: 1; min-width: 200px; border-left: 1px solid #F1F5F9; padding-left: 1.5rem;">
                        <div style="font-size: 0.75rem; font-weight: 700; color: #94A3B8; text-transform: uppercase; margin-bottom: 0.4rem; letter-spacing: 0.05em;">Role Fit Metrics</div>
                        <div style="font-size: 0.8rem; color: #334155; margin-bottom: 0.25rem;">
                            💼 <strong>Experience req:</strong> {rec['experience']}
                            <div style="color: #64748B; font-size: 0.72rem; margin-left: 1.1rem;">Candidate has: {rec['candidate_experience']}</div>
                        </div>
                        <div style="font-size: 0.8rem; color: #334155;">
                            🎓 <strong>Education req:</strong> {rec['education']}
                            <div style="color: #64748B; font-size: 0.72rem; margin-left: 1.1rem;">Candidate has: {rec['candidate_education']}</div>
                        </div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        # Extracted Raw Text display (for verification)
        with st.expander("🔍 View Extracted Text Details"):
            st.code(raw_text[:2000] + ("..." if len(raw_text) > 2000 else ""), language="text")

with col2:
    st.markdown("### 📊 Screening History (Database Logs)")
    
    # Reload records from SQLite database to show real-time history
    try:
        history = get_latest_results(limit=10)
        if history:
            for item in history:
                # Render a nice dashboard timeline card
                st.markdown(f"""
                <div style="background-color: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 8px; padding: 1rem; margin-bottom: 0.75rem;">
                    <div style="font-weight: 600; color: #1E293B; font-size: 0.95rem;">{item['filename']}</div>
                    <div style="color: #64748B; font-size: 0.85rem;">Applicant: {item['name']} ({item['email']})</div>
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 0.5rem;">
                        <span class="pill">{item['category']}</span>
                        <span style="color: #94A3B8; font-size: 0.75rem;">{item['created_at']}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # If there are cached recommendations in history, allow expansion to see them!
                if item.get('recommendations'):
                    try:
                        recs_list = json.loads(item['recommendations'])
                        with st.expander("View Top Matches"):
                            for r in recs_list[:3]:  # Top 3 matches
                                st.markdown(f"""
                                <div style="font-size: 0.82rem; border-bottom: 1px solid #F1F5F9; padding: 0.25rem 0;">
                                    <strong>{r['title']}</strong> at {r['company']}<br/>
                                    <span style="color: #4F46E5; font-weight:600;">{r['final_score']}% Match</span> &nbsp;|&nbsp; <span style="color:#64748B;">{r['fit_label']}</span>
                                </div>
                                """, unsafe_allow_html=True)
                    except Exception:
                        pass
        else:
            st.info("No screening logs found in SQLite history. Upload a resume file to populate logs.")
    except Exception as e:
        st.error(f"Failed to read database logs: {e}")
