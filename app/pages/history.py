"""
SmartHire History Page Module
Professional resume history page with view/download/delete actions
"""

import streamlit as st
import json
from datetime import datetime
from ui_components import (
    render_custom_css, card, badge, metric_card, divider
)
from src.data.db import get_latest_results


def render_history_page():
    """Render the professional history page."""
    # Apply custom CSS
    render_custom_css()
    
    st.markdown("# 📜 Resume History")
    st.markdown("View and manage your previous resume screenings.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Load history from database
    try:
        history = get_latest_results(limit=20)
    except Exception as e:
        st.error(f"Failed to load history: {e}")
        return
    
    if not history:
        st.info("No screening history found. Upload a resume to get started.")
        return
    
    # Summary Stats
    st.markdown("### 📊 History Overview")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        metric_card(label="Total Uploads", value=str(len(history)))
    
    with col2:
        categories = set([item['category'] for item in history])
        metric_card(label="Categories", value=str(len(categories)))
    
    with col3:
        metric_card(label="Latest Upload", value=history[0]['created_at'][:10] if history else "N/A")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # History Cards
    st.markdown("### 📋 Screening Records")
    st.markdown("<br>", unsafe_allow_html=True)
    
    for i, item in enumerate(history):
        # Parse recommendations if available
        recommendations = []
        if item.get('recommendations'):
            try:
                recommendations = json.loads(item['recommendations'])
            except:
                pass
        
        # Get top score
        top_score = 0
        if recommendations:
            top_score = max([r.get('final_score', 0) for r in recommendations])
        
        # Determine color based on score
        if top_score >= 70:
            score_color = "#10b981"
            badge_variant = "success"
        elif top_score >= 50:
            score_color = "#f59e0b"
            badge_variant = "warning"
        else:
            score_color = "#ef4444"
            badge_variant = "danger"
        
        # Render history card
        st.markdown(f"""
        <div style="background: white; border: 1px solid #e2e8f0; border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
            <div style="display: flex; justify-content: space-between; align-items: start;">
                <div>
                    <h4 style="margin: 0 0 0.5rem 0; font-weight: 700; font-size: 1.125rem;">{item['filename']}</h4>
                    <div style="color: #64748b; font-size: 0.875rem; margin-bottom: 0.5rem;">
                        👤 {item['name']} ({item['email']})
                    </div>
                    <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
                        <span class="badge badge-primary">{item['category']}</span>
                        <span style="color: {score_color}; font-weight: 600; font-size: 0.875rem;">🎯 {top_score:.1f}% Match</span>
                    </div>
                </div>
                <div style="text-align: right;">
                    <div style="color: #94a3b8; font-size: 0.75rem; margin-bottom: 0.5rem;">{item['created_at']}</div>
                    <div style="font-size: 0.875rem; color: #64748b;">
                        {len(recommendations)} job(s) found
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Expandable details
        with st.expander(f"View Details for {item['filename']}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("##### 📋 Information")
                st.markdown(f"**Filename:** {item['filename']}")
                st.markdown(f"**Category:** {item['category']}")
                st.markdown(f"**Uploaded:** {item['created_at']}")
                st.markdown(f"**User:** {item['name']}")
                st.markdown(f"**Email:** {item['email']}")
            
            with col2:
                st.markdown("##### 📊 Results")
                if recommendations:
                    st.markdown(f"**Jobs Found:** {len(recommendations)}")
                    st.markdown(f"**Top Score:** {top_score:.1f}%")
                    
                    st.markdown("##### Top 3 Matches:")
                    for j, rec in enumerate(recommendations[:3], 1):
                        st.markdown(f"{j}. **{rec['title']}** at {rec['company']}")
                        st.markdown(f"   - {rec['final_score']:.1f}% match")
                else:
                    st.info("No recommendations available")
            
            # Action buttons
            st.markdown("##### 🎬 Actions")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button(f"📥 Download Report", key=f"download_{i}", use_container_width=True):
                    st.session_state.selected_history_item = item
                    st.session_state.current_page = "download"
                    st.rerun()
            
            with col2:
                if st.button(f"🔍 View Analysis", key=f"view_{i}", use_container_width=True):
                    # Load results into session state
                    if recommendations:
                        st.session_state.results = {
                            'filename': item['filename'],
                            'category': item['category'],
                            'detailed_recommendations': recommendations,
                            'top_score': top_score,
                            'char_count': 0  # Not available in history
                        }
                        st.session_state.current_page = "results"
                        st.rerun()
                    else:
                        st.warning("Detailed results not available in history")
            
            with col3:
                if st.button(f"🗑️ Delete", key=f"delete_{i}", use_container_width=True):
                    st.warning("Delete functionality requires database update. Feature coming soon!")
        
        st.markdown("<br>", unsafe_allow_html=True)
    
    # Clear History Button
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🗑️ Clear All History", use_container_width=True):
            st.warning("Clear history functionality requires database update. Feature coming soon!")
