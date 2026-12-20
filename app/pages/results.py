"""
SmartHire Results Dashboard Module
Professional results dashboard with comprehensive analysis
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from ui_components import (
    render_custom_css, metric_card, job_match_card, 
    badge, card, divider, chart_container
)


def render_results_page():
    """Render the professional results dashboard."""
    # Apply custom CSS
    render_custom_css()
    
    # Check if results exist
    if 'results' not in st.session_state:
        st.error("No results available. Please upload and process a resume first.")
        return
    
    results = st.session_state.results
    
    st.markdown("# 📊 Analysis Results")
    st.markdown("Comprehensive analysis of your resume with job recommendations and fit scores.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Top Metrics Row
    st.markdown("### 🎯 Overall Performance")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        metric_card(
            label="Predicted Category",
            value=results['category'],
            color="#8b5cf6"
        )
    
    with col2:
        top_score = results['top_score']
        metric_card(
            label="Best Match Score",
            value=f"{top_score:.1f}%",
            color="#10b981" if top_score >= 70 else "#f59e0b"
        )
    
    with col3:
        metric_card(
            label="Jobs Analyzed",
            value=str(len(results['detailed_recommendations'])),
            color="#3b82f6"
        )
    
    with col4:
        metric_card(
            label="Resume Quality",
            value="High",
            color="#10b981"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Fit Score Breakdown
    st.markdown("### 📈 Fit Score Breakdown")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Get the top recommendation for breakdown
    if results['detailed_recommendations']:
        top_rec = results['detailed_recommendations'][0]
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Skills Match", f"{top_rec['skills_score']}%", delta=f"{top_rec['skills_score']}/100")
        
        with col2:
            st.metric("Experience Match", f"{top_rec['experience_score']}%", delta=f"{top_rec['experience_score']}/100")
        
        with col3:
            st.metric("Education Match", f"{top_rec['education_score']}%", delta=f"{top_rec['education_score']}/100")
        
        with col4:
            # Calculate semantic score from final score
            semantic_score = top_rec['final_score'] - (top_rec['skills_score'] * 0.4) - (top_rec['experience_score'] * 0.15) - (top_rec['education_score'] * 0.15)
            semantic_score = max(0, min(100, semantic_score / 0.3))  # Normalize to 0-100
            st.metric("Semantic Match", f"{semantic_score:.1f}%", delta=f"{semantic_score:.1f}/100")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Job Recommendations Section
    st.markdown("### 💼 Top Job Recommendations")
    st.markdown("<br>", unsafe_allow_html=True)
    
    for i, job in enumerate(results['detailed_recommendations'], 1):
        st.markdown(f"#### Recommendation #{i}")
        job_match_card(job)
        st.markdown("<br>", unsafe_allow_html=True)
    
    # Skills Analysis Section
    st.markdown("### 🔍 Skills Analysis")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if results['detailed_recommendations']:
        # Aggregate all skills
        all_matched = set()
        all_missing = set()
        
        for job in results['detailed_recommendations']:
            all_matched.update(job.get('matched_skills', []))
            all_missing.update(job.get('missing_skills', []))
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### ✅ Matched Skills")
            if all_matched:
                for skill in sorted(all_matched):
                    badge(skill, "success")
                    st.markdown("&nbsp;", unsafe_allow_html=True)
            else:
                st.info("No matched skills found")
        
        with col2:
            st.markdown("#### ❌ Missing Skills")
            if all_missing:
                for skill in sorted(all_missing):
                    badge(skill, "danger")
                    st.markdown("&nbsp;", unsafe_allow_html=True)
            else:
                st.success("All required skills matched!")
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Cluster Information
    st.markdown("### 📁 Job Cluster Analysis")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if results['detailed_recommendations']:
        clusters = {}
        for job in results['detailed_recommendations']:
            cluster = job.get('cluster_domain', 'Unknown')
            clusters[cluster] = clusters.get(cluster, 0) + 1
        
        for cluster, count in clusters.items():
            card(
                title=cluster,
                content=f"{count} job(s) in this cluster",
                icon="🏢"
            )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Action Buttons
    st.markdown("### 📥 Export Results")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📄 Download PDF Report", use_container_width=True):
            st.session_state.current_page = "download"
            st.session_state.download_format = "pdf"
            st.rerun()
    
    with col2:
        if st.button("📊 Download CSV", use_container_width=True):
            st.session_state.current_page = "download"
            st.session_state.download_format = "csv"
            st.rerun()
    
    with col3:
        if st.button("🔧 Download JSON", use_container_width=True):
            st.session_state.current_page = "download"
            st.session_state.download_format = "json"
            st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # View Analytics Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📈 View Detailed Analytics", use_container_width=True, type="secondary"):
            st.session_state.current_page = "analytics"
            st.rerun()
