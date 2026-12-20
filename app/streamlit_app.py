"""
SmartHire AI - Professional Recruitment Portal
Main application entry point with integrated page navigation
"""

import sys
from pathlib import Path

# Add project root to sys.path to allow src package imports
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

import streamlit as st
from src.data.db import init_db

# Import page modules
from pages import landing, upload, processing, results, analytics, download, history, settings
from sidebar import render_sidebar

# Set page config
st.set_page_config(
    page_title="SmartHire AI - Professional Recruitment Portal",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
init_db()

# Initialize session state for page navigation
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'landing'

# Render sidebar
with st.sidebar:
    render_sidebar()

# Main content area based on current page
if st.session_state.current_page == 'landing':
    landing.render_landing_page()

elif st.session_state.current_page == 'upload':
    upload.render_upload_page()

elif st.session_state.current_page == 'processing':
    processing.render_processing_page()

elif st.session_state.current_page == 'results':
    results.render_results_page()

elif st.session_state.current_page == 'analytics':
    analytics.render_analytics_page()

elif st.session_state.current_page == 'download':
    download.render_download_page()

elif st.session_state.current_page == 'history':
    history.render_history_page()

elif st.session_state.current_page == 'settings':
    settings.render_settings_page()

else:
    # Default to landing page
    st.session_state.current_page = 'landing'
    landing.render_landing_page()
