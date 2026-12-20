"""
SmartHire Sidebar Module
Professional sidebar with user profile and statistics
"""

import streamlit as st
from ui_components import profile_card, divider
from src.data.db import get_latest_results


def render_sidebar():
    """Render the professional sidebar with user profile and statistics."""
    # Initialize session state for user info
    if 'user_name' not in st.session_state:
        st.session_state.user_name = "John Doe"
    if 'user_email' not in st.session_state:
        st.session_state.user_email = "john.doe@example.com"
    
    # User Profile Section
    st.markdown("### 👤 User Profile")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # User Input
    user_name = st.text_input(
        "Full Name",
        value=st.session_state.user_name,
        help="Enter your full name"
    )
    user_email = st.text_input(
        "Email Address",
        value=st.session_state.user_email,
        help="Enter your email address"
    )
    
    # Update session state
    st.session_state.user_name = user_name
    st.session_state.user_email = user_email
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Load user statistics
    try:
        history = get_latest_results(limit=100)
        
        # Calculate statistics
        total_uploads = len(history)
        
        if total_uploads > 0:
            # Calculate average score
            total_score = 0
            score_count = 0
            
            categories = {}
            
            for item in history:
                if item.get('recommendations'):
                    try:
                        import json
                        recommendations = json.loads(item['recommendations'])
                        if recommendations:
                            top_score = max([r.get('final_score', 0) for r in recommendations])
                            total_score += top_score
                            score_count += 1
                            
                            # Track categories
                            cat = item['category']
                            categories[cat] = categories.get(cat, 0) + 1
                    except:
                        pass
            
            avg_score = (total_score / score_count) if score_count > 0 else 0
            
            # Find best matching category
            best_match = max(categories.keys(), key=lambda k: categories[k]) if categories else "N/A"
            
            # Get last upload date
            last_upload = history[0]['created_at'][:10] if history else "N/A"
        else:
            avg_score = 0
            best_match = "N/A"
            last_upload = "N/A"
        
        stats = {
            'uploads': total_uploads,
            'avg_score': f"{avg_score:.1f}%" if avg_score > 0 else "N/A",
            'best_match': best_match,
            'last_upload': last_upload
        }
        
        # Render profile card
        profile_card(user_name, user_email, stats)
        
    except Exception as e:
        # Fallback if database fails
        stats = {
            'uploads': 0,
            'avg_score': "N/A",
            'best_match': "N/A",
            'last_upload': "N/A"
        }
        profile_card(user_name, user_email, stats)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Navigation Section
    st.markdown("### 🧭 Navigation")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Navigation buttons
    if st.button("🏠 Landing Page", use_container_width=True, key="nav_landing"):
        st.session_state.current_page = "landing"
        st.rerun()
    
    if st.button("📄 Upload Resume", use_container_width=True, key="nav_upload"):
        st.session_state.current_page = "upload"
        st.rerun()
    
    if st.button("📜 History", use_container_width=True, key="nav_history"):
        st.session_state.current_page = "history"
        st.rerun()
    
    if st.button("⚙️ Settings", use_container_width=True, key="nav_settings"):
        st.session_state.current_page = "settings"
        st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # System Information
    st.markdown("### 💻 System Info")
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style="font-size: 0.875rem; color: white;">
        <div style="margin-bottom: 0.5rem;">
            <strong>Version:</strong> 2.0.0
        </div>
        <div style="margin-bottom: 0.5rem;">
            <strong>Model:</strong> Linear SVM
        </div>
        <div style="margin-bottom: 0.5rem;">
            <strong>Database:</strong> SQLite
        </div>
        <div>
            <strong>Status:</strong> 🟢 Online
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Quick Actions
    st.markdown("### ⚡ Quick Actions")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("🔄 New Analysis", use_container_width=True, key="nav_new"):
        st.session_state.current_page = "upload"
        st.session_state.uploaded_file = None
        st.session_state.results = None
        st.rerun()
    
    if 'results' in st.session_state:
        if st.button("📊 View Results", use_container_width=True, key="nav_results"):
            st.session_state.current_page = "results"
            st.rerun()
        
        if st.button("📈 Analytics", use_container_width=True, key="nav_analytics"):
            st.session_state.current_page = "analytics"
            st.rerun()
