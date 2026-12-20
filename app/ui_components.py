"""
SmartHire UI Components Module
Reusable professional UI components for the AI Recruitment Portal
"""

import streamlit as st
from typing import Optional, List, Dict, Any


def get_custom_css() -> str:
    """
    Returns comprehensive custom CSS for professional Blue/Purple/White theme.
    """
    return """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
        
        /* Global Typography */
        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        /* Hide Streamlit default elements */
        .stApp [data-testid="stSidebarContent"] {
            background: linear-gradient(180deg, #1e1b4b 0%, #312e81 100%);
        }
        
        /* Custom Scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #f1f5f9;
        }
        ::-webkit-scrollbar-thumb {
            background: #cbd5e1;
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #94a3b8;
        }
        
        /* Gradient Text */
        .gradient-text {
            background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        /* Card Styles */
        .card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 1.5rem;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            transition: all 0.3s ease;
        }
        
        .card:hover {
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
            transform: translateY(-2px);
        }
        
        .card-gradient {
            background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
            color: white;
            border: none;
        }
        
        /* Metric Card */
        .metric-card {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 1.25rem;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        }
        
        .metric-value {
            font-size: 2rem;
            font-weight: 700;
            color: #1e293b;
        }
        
        .metric-label {
            font-size: 0.875rem;
            color: #64748b;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        
        /* Badge/Pill Styles */
        .badge {
            display: inline-flex;
            align-items: center;
            padding: 0.25rem 0.75rem;
            border-radius: 9999px;
            font-size: 0.75rem;
            font-weight: 600;
            letter-spacing: 0.025em;
        }
        
        .badge-primary {
            background: #dbeafe;
            color: #1d4ed8;
            border: 1px solid #bfdbfe;
        }
        
        .badge-success {
            background: #dcfce7;
            color: #166534;
            border: 1px solid #bbf7d0;
        }
        
        .badge-warning {
            background: #fef3c7;
            color: #92400e;
            border: 1px solid #fde68a;
        }
        
        .badge-danger {
            background: #fee2e2;
            color: #991b1b;
            border: 1px solid #fecaca;
        }
        
        .badge-purple {
            background: #f3e8ff;
            color: #7c3aed;
            border: 1px solid #e9d5ff;
        }
        
        /* Button Styles */
        .btn-primary {
            background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 0.75rem 1.5rem;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4);
        }
        
        /* Progress Bar */
        .progress-container {
            background: #e2e8f0;
            border-radius: 9999px;
            height: 8px;
            overflow: hidden;
        }
        
        .progress-bar {
            height: 100%;
            background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%);
            border-radius: 9999px;
            transition: width 0.3s ease;
        }
        
        /* Status Indicator */
        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 0.5rem;
        }
        
        .status-success {
            background: #10b981;
        }
        
        .status-warning {
            background: #f59e0b;
        }
        
        .status-error {
            background: #ef4444;
        }
        
        /* Hero Section */
        .hero-section {
            background: linear-gradient(135deg, #1e1b4b 0%, #312e81 50%, #4c1d95 100%);
            color: white;
            padding: 4rem 2rem;
            border-radius: 24px;
            text-align: center;
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
        }
        
        /* Feature Card */
        .feature-card {
            background: white;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 2rem;
            text-align: center;
            transition: all 0.3s ease;
        }
        
        .feature-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
        }
        
        /* Upload Zone */
        .upload-zone {
            border: 2px dashed #cbd5e1;
            border-radius: 16px;
            padding: 3rem;
            text-align: center;
            background: #f8fafc;
            transition: all 0.3s ease;
        }
        
        .upload-zone:hover {
            border-color: #3b82f6;
            background: #eff6ff;
        }
        
        /* Job Match Card */
        .job-card {
            background: white;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
            transition: all 0.3s ease;
        }
        
        .job-card:hover {
            box-shadow: 0 8px 16px rgba(0, 0, 0, 0.1);
        }
        
        /* Skill Tag */
        .skill-tag {
            display: inline-block;
            padding: 0.25rem 0.75rem;
            border-radius: 6px;
            font-size: 0.75rem;
            font-weight: 500;
            margin: 0.25rem;
        }
        
        .skill-matched {
            background: #dcfce7;
            color: #166534;
        }
        
        .skill-missing {
            background: #fee2e2;
            color: #991b1b;
        }
        
        /* Footer */
        .footer {
            background: #1e1b4b;
            color: white;
            padding: 2rem;
            border-radius: 16px;
            margin-top: 2rem;
        }
        
        /* Sidebar Profile */
        .profile-card {
            background: rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.2);
            border-radius: 12px;
            padding: 1.5rem;
            color: white;
        }
        
        /* Divider */
        .divider {
            height: 1px;
            background: linear-gradient(90deg, transparent, #e2e8f0, transparent);
            margin: 1.5rem 0;
        }
        
        /* Animation */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .animate-fade-in {
            animation: fadeIn 0.5s ease-out;
        }
        
        /* Chart Container */
        .chart-container {
            background: white;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 1.5rem;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        }
    </style>
    """


def render_custom_css():
    """Inject custom CSS into Streamlit app."""
    st.markdown(get_custom_css(), unsafe_allow_html=True)


def card(title: str, content: str, icon: Optional[str] = None, gradient: bool = False) -> None:
    """
    Render a professional card component.
    
    Args:
        title: Card title
        content: Card content
        icon: Optional emoji icon
        gradient: Whether to use gradient background
    """
    card_class = "card card-gradient" if gradient else "card"
    icon_html = f'<div style="font-size: 2rem; margin-bottom: 0.5rem;">{icon}</div>' if icon else ""
    
    st.markdown(f"""
    <div class="{card_class} animate-fade-in">
        {icon_html}
        <h3 style="margin: 0 0 0.5rem 0; font-weight: 700; font-size: 1.25rem;">{title}</h3>
        <p style="margin: 0; color: {'white' if gradient else '#64748b'}; line-height: 1.6;">{content}</p>
    </div>
    """, unsafe_allow_html=True)


def metric_card(label: str, value: str, delta: Optional[str] = None, color: str = "#3b82f6") -> None:
    """
    Render a metric card with label, value, and optional delta.
    
    Args:
        label: Metric label
        value: Metric value
        delta: Optional delta/change indicator
        color: Accent color
    """
    delta_html = f'<div style="color: #10b981; font-size: 0.875rem; margin-top: 0.25rem;">{delta}</div>' if delta else ""
    
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value" style="color: {color};">{value}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)


def badge(text: str, variant: str = "primary") -> None:
    """
    Render a badge/pill component.
    
    Args:
        text: Badge text
        variant: Badge variant (primary, success, warning, danger, purple)
    """
    badge_class = f"badge badge-{variant}"
    st.markdown(f'<span class="{badge_class}">{text}</span>', unsafe_allow_html=True)


def progress_bar(percentage: float, label: Optional[str] = None) -> None:
    """
    Render a custom progress bar.
    
    Args:
        percentage: Progress percentage (0-100)
        label: Optional label
    """
    label_html = f'<div style="font-size: 0.875rem; font-weight: 500; margin-bottom: 0.5rem;">{label}</div>' if label else ""
    
    st.markdown(f"""
    <div>
        {label_html}
        <div class="progress-container">
            <div class="progress-bar" style="width: {percentage}%"></div>
        </div>
        <div style="text-align: right; font-size: 0.75rem; color: #64748b; margin-top: 0.25rem;">{percentage}%</div>
    </div>
    """, unsafe_allow_html=True)


def status_indicator(text: str, status: str = "success") -> None:
    """
    Render a status indicator with dot.
    
    Args:
        text: Status text
        status: Status type (success, warning, error)
    """
    status_class = f"status-{status}"
    st.markdown(f"""
    <div style="display: flex; align-items: center;">
        <span class="status-dot {status_class}"></span>
        <span style="font-size: 0.875rem; font-weight: 500;">{text}</span>
    </div>
    """, unsafe_allow_html=True)


def hero_section(title: str, subtitle: str, cta_text: str, cta_link: str) -> None:
    """
    Render a hero section with gradient background.
    
    Args:
        title: Hero title
        subtitle: Hero subtitle
        cta_text: Call-to-action button text
        cta_link: Call-to-action link
    """
    st.markdown(f"""
    <div class="hero-section">
        <h1 style="font-size: 3rem; font-weight: 800; margin: 0 0 1rem 0; line-height: 1.2;">{title}</h1>
        <p style="font-size: 1.25rem; margin: 0 0 2rem 0; opacity: 0.9;">{subtitle}</p>
        <a href="{cta_link}" style="display: inline-block; background: white; color: #3b82f6; padding: 1rem 2rem; border-radius: 8px; text-decoration: none; font-weight: 600; transition: all 0.3s ease;">
            {cta_text}
        </a>
    </div>
    """, unsafe_allow_html=True)


def feature_card(title: str, description: str, icon: str) -> None:
    """
    Render a feature card.
    
    Args:
        title: Feature title
        description: Feature description
        icon: Feature icon (emoji)
    """
    st.markdown(f"""
    <div class="feature-card">
        <div style="font-size: 3rem; margin-bottom: 1rem;">{icon}</div>
        <h3 style="margin: 0 0 0.5rem 0; font-weight: 700; font-size: 1.25rem;">{title}</h3>
        <p style="margin: 0; color: #64748b; line-height: 1.6;">{description}</p>
    </div>
    """, unsafe_allow_html=True)


def upload_zone(title: str, description: str, formats: List[str]) -> None:
    """
    Render a professional upload zone.
    
    Args:
        title: Upload zone title
        description: Upload zone description
        formats: List of supported formats
    """
    formats_str = ", ".join(formats).upper()
    st.markdown(f"""
    <div class="upload-zone">
        <div style="font-size: 3rem; margin-bottom: 1rem;">📄</div>
        <h3 style="margin: 0 0 0.5rem 0; font-weight: 700; font-size: 1.25rem;">{title}</h3>
        <p style="margin: 0 0 1rem 0; color: #64748b;">{description}</p>
        <div class="badge badge-purple" style="font-size: 0.875rem;">Supported: {formats_str}</div>
    </div>
    """, unsafe_allow_html=True)


def job_match_card(job: Dict[str, Any]) -> None:
    """
    Render a professional job match card.
    
    Args:
        job: Job details dictionary
    """
    score = job.get('final_score', 0)
    label = job.get('fit_label', 'Unknown')
    
    # Determine color based on score
    if score >= 80:
        color = "#10b981"
        bg_color = "#dcfce7"
    elif score >= 60:
        color = "#3b82f6"
        bg_color = "#dbeafe"
    elif score >= 40:
        color = "#f59e0b"
        bg_color = "#fef3c7"
    else:
        color = "#64748b"
        bg_color = "#f1f5f9"
    
    # Render skills
    matched_skills = job.get('matched_skills', [])
    missing_skills = job.get('missing_skills', [])
    
    matched_html = " ".join([f'<span class="skill-tag skill-matched">{s}</span>' for s in matched_skills[:5]])
    missing_html = " ".join([f'<span class="skill-tag skill-missing">{s}</span>' for s in missing_skills[:5]])
    
    st.markdown(f"""
    <div class="job-card">
        <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 1rem;">
            <div>
                <h3 style="margin: 0 0 0.25rem 0; font-weight: 700; font-size: 1.125rem;">{job.get('title', 'N/A')}</h3>
                <div style="color: #64748b; font-size: 0.875rem;">
                    🏢 {job.get('company', 'N/A')} • 📍 {job.get('location', 'N/A')}
                </div>
            </div>
            <div style="text-align: right;">
                <div style="background: {bg_color}; color: {color}; padding: 0.5rem 1rem; border-radius: 8px; font-weight: 700; font-size: 1.125rem;">
                    {score}%
                </div>
                <div style="color: {color}; font-size: 0.75rem; font-weight: 600; margin-top: 0.25rem;">{label}</div>
            </div>
        </div>
        
        <div class="divider"></div>
        
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-bottom: 1rem;">
            <div>
                <div style="font-size: 0.75rem; font-weight: 600; color: #94a3b8; text-transform: uppercase; margin-bottom: 0.5rem;">Matched Skills</div>
                <div>{matched_html if matched_html else '<span style="color: #94a3b8; font-style: italic;">None</span>'}</div>
            </div>
            <div>
                <div style="font-size: 0.75rem; font-weight: 600; color: #94a3b8; text-transform: uppercase; margin-bottom: 0.5rem;">Missing Skills</div>
                <div>{missing_html if missing_html else '<span style="color: #94a3b8; font-style: italic;">None</span>'}</div>
            </div>
        </div>
        
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; font-size: 0.875rem;">
            <div>
                <span style="color: #64748b;">💼 Experience:</span> {job.get('experience', 'N/A')}
            </div>
            <div>
                <span style="color: #64748b;">🎓 Education:</span> {job.get('education', 'N/A')}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def profile_card(name: str, email: str, stats: Dict[str, Any]) -> None:
    """
    Render a user profile card in sidebar.
    
    Args:
        name: User name
        email: User email
        stats: Dictionary of user statistics
    """
    st.markdown(f"""
    <div class="profile-card">
        <div style="text-align: center; margin-bottom: 1.5rem;">
            <div style="width: 80px; height: 80px; background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%); border-radius: 50%; margin: 0 auto 1rem; display: flex; align-items: center; justify-content: center; font-size: 2rem;">
                👤
            </div>
            <h3 style="margin: 0 0 0.25rem 0; font-weight: 700;">{name}</h3>
            <p style="margin: 0; opacity: 0.8; font-size: 0.875rem;">{email}</p>
        </div>
        
        <div class="divider" style="background: rgba(255,255,255,0.2);"></div>
        
        <div style="font-size: 0.875rem;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="opacity: 0.8;">Total Uploads</span>
                <span style="font-weight: 600;">{stats.get('uploads', 0)}</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="opacity: 0.8;">Avg Score</span>
                <span style="font-weight: 600;">{stats.get('avg_score', 0)}%</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
                <span style="opacity: 0.8;">Best Match</span>
                <span style="font-weight: 600;">{stats.get('best_match', 'N/A')}</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def footer() -> None:
    """Render a professional footer."""
    st.markdown("""
    <div class="footer">
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 2rem;">
            <div>
                <h4 style="margin: 0 0 1rem 0; font-weight: 700;">SmartHire AI</h4>
                <p style="margin: 0; opacity: 0.8; font-size: 0.875rem;">Next-generation AI-powered recruitment platform</p>
            </div>
            <div>
                <h4 style="margin: 0 0 1rem 0; font-weight: 700;">Resources</h4>
                <div style="opacity: 0.8; font-size: 0.875rem;">
                    <div style="margin-bottom: 0.5rem;">📚 Documentation</div>
                    <div style="margin-bottom: 0.5rem;">💻 GitHub</div>
                    <div>🔗 LinkedIn</div>
                </div>
            </div>
            <div>
                <h4 style="margin: 0 0 1rem 0; font-weight: 700;">Version</h4>
                <div style="opacity: 0.8; font-size: 0.875rem;">
                    <div>v2.0.0</div>
                    <div style="margin-top: 0.5rem;">© 2024 SmartHire AI</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def divider() -> None:
    """Render a styled divider."""
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


def chart_container(title: str, content: str) -> None:
    """
    Render a chart container with title.
    
    Args:
        title: Chart title
        content: Chart HTML content
    """
    st.markdown(f"""
    <div class="chart-container">
        <h3 style="margin: 0 0 1rem 0; font-weight: 700; font-size: 1.125rem;">{title}</h3>
        {content}
    </div>
    """, unsafe_allow_html=True)
