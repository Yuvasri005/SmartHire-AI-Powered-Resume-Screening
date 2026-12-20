"""
SmartHire Upload Page Module
Professional resume upload page with drag-and-drop functionality
"""

import streamlit as st
from pathlib import Path
from ui_components import (
    render_custom_css, upload_zone, status_indicator, 
    progress_bar, card, metric_card
)
from src.parsing.resume_parser import parse_resume


def render_upload_page():
    """Render the professional upload page."""
    # Apply custom CSS
    render_custom_css()
    
    st.markdown("# 📄 Upload Your Resume")
    st.markdown("Upload your resume in PDF, DOCX, or TXT format for AI-powered analysis.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Upload Zone
    upload_zone(
        title="Drag & Drop Your Resume",
        description="Click to browse or drag and drop your resume file here",
        formats=["pdf", "docx", "txt"]
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # File Uploader
    uploaded_file = st.file_uploader(
        "",
        type=["pdf", "docx", "txt"],
        label_visibility="collapsed",
        help="Supported formats: PDF, DOCX, TXT (Max size: 10MB)"
    )
    
    if uploaded_file is not None:
        filename = uploaded_file.name
        file_extension = Path(filename).suffix
        file_size = len(uploaded_file.getvalue()) / 1024  # KB
        
        # File Info Card
        st.markdown("### 📋 File Information")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            metric_card(label="File Name", value=filename[:20] + "..." if len(filename) > 20 else filename)
        
        with col2:
            metric_card(label="File Size", value=f"{file_size:.1f} KB")
        
        with col3:
            metric_card(label="File Type", value=file_extension.upper().replace(".", ""))
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # File Validation
        if file_size > 10240:  # 10MB
            st.error("❌ File size exceeds 10MB limit. Please upload a smaller file.")
            return
        
        # Resume Preview
        st.markdown("### 👁️ Resume Preview")
        with st.expander("Click to preview extracted text"):
            try:
                preview_text = parse_resume(uploaded_file, file_extension)
                st.text_area("Extracted Text", preview_text[:1000] + "..." if len(preview_text) > 1000 else preview_text, height=200)
                st.success(f"✓ Successfully extracted {len(preview_text)} characters")
            except Exception as e:
                st.error(f"Failed to preview file: {e}")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Analyze Button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🚀 Analyze Resume", use_container_width=True, type="primary"):
                st.session_state.uploaded_file = uploaded_file
                st.session_state.file_extension = file_extension
                st.session_state.filename = filename
                st.session_state.current_page = "processing"
                st.rerun()
    
    else:
        # Tips Section
        st.markdown("### 💡 Tips for Better Results")
        col1, col2 = st.columns(2)
        
        with col1:
            card(
                title="Format Guidelines",
                content="Use standard resume formats with clear section headers. Avoid complex layouts or graphics that might interfere with text extraction.",
                icon="📝"
            )
        
        with col2:
            card(
                title="Content Tips",
                content="Include detailed skills, work experience, education, and certifications. The more information you provide, the better our AI can match you.",
                icon="✨"
            )
