"""
SmartHire Landing Page Module
Professional landing page with hero section and features
"""

import streamlit as st
from ui_components import (
    render_custom_css, hero_section, feature_card, 
    card, divider, footer
)


def render_landing_page():
    """Render the professional landing page."""
    # Apply custom CSS
    render_custom_css()
    
    # Hero Section
    hero_section(
        title="Transform Your Hiring Process with AI",
        subtitle="SmartHire uses advanced machine learning to screen resumes, match candidates with perfect jobs, and provide detailed fit analysis in seconds.",
        cta_text="Upload Your Resume",
        cta_link="#upload"
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Features Section
    st.markdown("### 🚀 Why Choose SmartHire?")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        feature_card(
            title="AI-Powered Classification",
            description="Our Linear SVM classifier accurately categorizes resumes into 24+ job categories with 73% accuracy.",
            icon="🤖"
        )
    
    with col2:
        feature_card(
            title="Smart Job Matching",
            description="TF-IDF similarity matching finds the best job opportunities from 50,000+ postings in our database.",
            icon="🎯"
        )
    
    with col3:
        feature_card(
            title="Detailed Fit Analysis",
            description="Comprehensive scoring based on skills, experience, education, and semantic matching.",
            icon="📊"
        )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Additional Features
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        feature_card(
            title="Skill Gap Analysis",
            description="Identify matched and missing skills with actionable insights.",
            icon="🔍"
        )
    
    with col2:
        feature_card(
            title="Real-time Processing",
            description="Get instant results with our streamlined processing pipeline.",
            icon="⚡"
        )
    
    with col3:
        feature_card(
            title="Job Clustering",
            description="Automatic job categorization into 8 industry domains.",
            icon="📁"
        )
    
    with col4:
        feature_card(
            title="History Tracking",
            description="Complete history of all your resume screenings and results.",
            icon="📜"
        )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # How It Works Section
    st.markdown("### 📋 How It Works")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        card(
            title="Step 1: Upload Resume",
            content="Upload your resume in PDF, DOCX, or TXT format. Our parser extracts text automatically.",
            icon="📄"
        )
    
    with col2:
        card(
            title="Step 2: AI Analysis",
            content="Our ML models classify your resume, find matching jobs, and calculate fit scores.",
            icon="🧠"
        )
    
    with col3:
        card(
            title="Step 3: Get Results",
            content="View detailed results with job recommendations, skill analysis, and fit metrics.",
            icon="🎉"
        )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Stats Section
    st.markdown("### 📈 Platform Statistics")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        metric_card(label="Resumes Analyzed", value="2,484+")
    
    with col2:
        metric_card(label="Job Postings", value="50,000+")
    
    with col3:
        metric_card(label="Categories", value="24+")
    
    with col4:
        metric_card(label="Accuracy", value="73%")
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # CTA Section
    st.markdown("""
    <div style="text-align: center; padding: 3rem; background: linear-gradient(135deg, #f0f9ff 0%, #e0e7ff 100%); border-radius: 16px;">
        <h2 style="margin: 0 0 1rem 0; font-weight: 700; font-size: 1.75rem;">Ready to Find Your Perfect Job?</h2>
        <p style="margin: 0 0 2rem 0; color: #64748b; font-size: 1.125rem;">Upload your resume now and let AI find the best opportunities for you.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Footer
    footer()
