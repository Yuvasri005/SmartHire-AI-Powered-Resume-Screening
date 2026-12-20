"""
SmartHire Settings Page Module
Professional settings page with theme, about, and system information
"""

import streamlit as st
from ui_components import (
    render_custom_css, card, metric_card, divider, footer
)


def render_settings_page():
    """Render the professional settings page."""
    # Apply custom CSS
    render_custom_css()
    
    st.markdown("# ⚙️ Settings")
    st.markdown("Configure your application preferences and view system information.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Theme Settings
    st.markdown("### 🎨 Theme Settings")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        card(
            title="Color Theme",
            content="Professional Blue + Purple + White theme optimized for enterprise use.",
            icon="🎨"
        )
    
    with col2:
        card(
            title="Typography",
            content="Inter font family for clean, modern, and professional appearance.",
            icon="🔤"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Display Settings
    st.markdown("### 🖥️ Display Settings")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        card(
            title="Layout",
            content="Wide layout optimized for desktop and tablet viewing.",
            icon="📐"
        )
    
    with col2:
        card(
            title="Animations",
            content="Smooth transitions and hover effects for better UX.",
            icon="✨"
        )
    
    with col3:
        card(
            title="Responsive",
            content="Fully responsive design that works on all devices.",
            icon="📱"
        )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # System Information
    st.markdown("### 💻 System Information")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        metric_card(label="Version", value="2.0.0")
    
    with col2:
        metric_card(label="Framework", value="Streamlit")
    
    with col3:
        metric_card(label="Python", value="3.8+")
    
    with col4:
        metric_card(label="Status", value="Online", color="#10b981")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ML Model Information
    st.markdown("### 🤖 ML Model Information")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        card(
            title="Resume Classifier",
            content="Linear SVM Classifier trained on 2,484 resumes across 24 categories with 73% accuracy.",
            icon="🧠"
        )
    
    with col2:
        card(
            title="Job Recommender",
            content="TF-IDF + Cosine Similarity matching against 50,000+ job postings.",
            icon="🎯"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        card(
            title="Fit Predictor",
            content="Multi-factor scoring: Skills (40%), Semantic (30%), Experience (15%), Education (15%).",
            icon="📊"
        )
    
    with col2:
        card(
            title="Job Clustering",
            content="K-Means unsupervised clustering with 8 industry domains.",
            icon="📁"
        )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Database Information
    st.markdown("### 🗄️ Database Information")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        metric_card(label="Database", value="SQLite")
    
    with col2:
        metric_card(label="Tables", value="3")
    
    with col3:
        metric_card(label="Location", value="Local")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 1.5rem;">
        <h4 style="margin: 0 0 1rem 0; font-weight: 700;">Database Schema</h4>
        <div style="font-size: 0.875rem; color: #64748b;">
            <div style="margin-bottom: 0.5rem;"><strong>users:</strong> id, name, email</div>
            <div style="margin-bottom: 0.5rem;"><strong>resumes:</strong> id, user_id, filename, extracted_text, uploaded_at</div>
            <div><strong>results:</strong> id, resume_id, category, recommendations, created_at</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Developer Information
    st.markdown("### 👨‍💻 Developer Information")
    st.markdown("<br>", unsafe_allow_html=True)
    
    card(
        title="SmartHire AI Development Team",
        content="Built with ❤️ using Python, Streamlit, scikit-learn, and modern web technologies. An AI-powered recruitment platform designed to transform the hiring process.",
        icon="🚀"
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Support Links
    st.markdown("### 📞 Support & Resources")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        card(
            title="Documentation",
            content="Complete documentation and API reference.",
            icon="📚"
        )
    
    with col2:
        card(
            title="GitHub",
            content="Source code and contribution guidelines.",
            icon="💻"
        )
    
    with col3:
        card(
            title="Contact",
            content="Get in touch with our support team.",
            icon="📧"
        )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Footer
    footer()
