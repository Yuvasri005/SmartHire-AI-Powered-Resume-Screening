"""
SmartHire Analytics Page Module
Professional analytics section with Plotly charts
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from collections import Counter
from ui_components import (
    render_custom_css, metric_card, chart_container, 
    card, divider
)


def render_analytics_page():
    """Render the professional analytics page with charts."""
    # Apply custom CSS
    render_custom_css()
    
    # Check if results exist
    if 'results' not in st.session_state:
        st.error("No results available. Please upload and process a resume first.")
        return
    
    results = st.session_state.results
    
    st.markdown("# 📈 Detailed Analytics")
    st.markdown("Comprehensive visual analysis of your resume and job matches.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Overall Score Gauge
    st.markdown("### 🎯 Overall Match Score")
    st.markdown("<br>", unsafe_allow_html=True)
    
    top_score = results['top_score']
    
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=top_score,
        title={'text': "Match Score %"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#8b5cf6"},
            'steps': [
                {'range': [0, 40], 'color': "#fee2e2"},
                {'range': [40, 60], 'color': "#fef3c7"},
                {'range': [60, 80], 'color': "#dbeafe"},
                {'range': [80, 100], 'color': "#dcfce7"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig_gauge.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=40, b=20),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    
    st.plotly_chart(fig_gauge, use_container_width=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Fit Score Breakdown Chart
    st.markdown("### 📊 Fit Score Breakdown")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if results['detailed_recommendations']:
        top_rec = results['detailed_recommendations'][0]
        
        categories = ['Skills', 'Experience', 'Education', 'Semantic']
        values = [
            top_rec['skills_score'],
            top_rec['experience_score'],
            top_rec['education_score'],
            max(0, min(100, (top_rec['final_score'] - (top_rec['skills_score'] * 0.4) - (top_rec['experience_score'] * 0.15) - (top_rec['education_score'] * 0.15)) / 0.3))
        ]
        
        colors = ['#3b82f6', '#8b5cf6', '#10b981', '#f59e0b']
        
        fig_breakdown = go.Figure(data=[
            go.Bar(
                x=categories,
                y=values,
                marker_color=colors,
                text=[f'{v:.1f}%' for v in values],
                textposition='auto'
            )
        ])
        
        fig_breakdown.update_layout(
            title="Component Scores",
            yaxis_title="Score (%)",
            height=350,
            margin=dict(l=20, r=20, t=40, b=20),
            plot_bgcolor='rgba(248,250,252,1)',
            showlegend=False
        )
        
        st.plotly_chart(fig_breakdown, use_container_width=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Job Recommendations Distribution
    st.markdown("### 💼 Job Recommendations Distribution")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if results['detailed_recommendations']:
        job_titles = [job['title'] for job in results['detailed_recommendations']]
        scores = [job['final_score'] for job in results['detailed_recommendations']]
        
        fig_jobs = go.Figure(data=[
            go.Bar(
                x=job_titles,
                y=scores,
                marker_color=['#10b981' if s >= 70 else '#f59e0b' if s >= 50 else '#ef4444' for s in scores],
                text=[f'{s:.1f}%' for s in scores],
                textposition='auto'
            )
        ])
        
        fig_jobs.update_layout(
            title="Match Scores by Job",
            yaxis_title="Match Score (%)",
            xaxis_title="Job Title",
            height=400,
            margin=dict(l=20, r=20, t=40, b=100),
            plot_bgcolor='rgba(248,250,252,1)',
            showlegend=False
        )
        
        st.plotly_chart(fig_jobs, use_container_width=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Skills Match Analysis
    st.markdown("### 🔍 Skills Match Analysis")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if results['detailed_recommendations']:
        # Aggregate skills across all jobs
        all_matched = []
        all_missing = []
        
        for job in results['detailed_recommendations']:
            all_matched.extend(job.get('matched_skills', []))
            all_missing.extend(job.get('missing_skills', []))
        
        matched_counts = Counter(all_matched)
        missing_counts = Counter(all_missing)
        
        # Get top 10 for each
        top_matched = matched_counts.most_common(10)
        top_missing = missing_counts.most_common(10)
        
        col1, col2 = st.columns(2)
        
        with col1:
            if top_matched:
                fig_matched = go.Figure(data=[
                    go.Bar(
                        x=[count for skill, count in top_matched],
                        y=[skill for skill, count in top_matched],
                        orientation='h',
                        marker_color='#10b981'
                    )
                ])
                
                fig_matched.update_layout(
                    title="Top Matched Skills",
                    xaxis_title="Frequency",
                    height=400,
                    margin=dict(l=20, r=20, t=40, b=20),
                    plot_bgcolor='rgba(248,250,252,1)',
                    showlegend=False
                )
                
                st.plotly_chart(fig_matched, use_container_width=True)
            else:
                st.info("No matched skills found")
        
        with col2:
            if top_missing:
                fig_missing = go.Figure(data=[
                    go.Bar(
                        x=[count for skill, count in top_missing],
                        y=[skill for skill, count in top_missing],
                        orientation='h',
                        marker_color='#ef4444'
                    )
                ])
                
                fig_missing.update_layout(
                    title="Top Missing Skills",
                    xaxis_title="Frequency",
                    height=400,
                    margin=dict(l=20, r=20, t=40, b=20),
                    plot_bgcolor='rgba(248,250,252,1)',
                    showlegend=False
                )
                
                st.plotly_chart(fig_missing, use_container_width=True)
            else:
                st.success("All skills matched!")
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Cluster Distribution
    st.markdown("### 📁 Job Cluster Distribution")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if results['detailed_recommendations']:
        clusters = {}
        for job in results['detailed_recommendations']:
            cluster = job.get('cluster_domain', 'Unknown')
            clusters[cluster] = clusters.get(cluster, 0) + 1
        
        if clusters:
            fig_cluster = go.Figure(data=[
                go.Pie(
                    labels=list(clusters.keys()),
                    values=list(clusters.values()),
                    hole=0.4,
                    marker=dict(colors=['#3b82f6', '#8b5cf6', '#10b981', '#f59e0b', '#ef4444', '#06b6d4', '#ec4899', '#6366f1'])
                )
            ])
            
            fig_cluster.update_layout(
                title="Jobs by Cluster",
                height=400,
                margin=dict(l=20, r=20, t=40, b=20),
                showlegend=True
            )
            
            st.plotly_chart(fig_cluster, use_container_width=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Experience vs Education Match
    st.markdown("### 📊 Experience & Education Match Analysis")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if results['detailed_recommendations']:
        exp_scores = [job['experience_score'] for job in results['detailed_recommendations']]
        edu_scores = [job['education_score'] for job in results['detailed_recommendations']]
        
        fig_exp_edu = go.Figure()
        
        fig_exp_edu.add_trace(go.Scatter(
            x=list(range(1, len(exp_scores) + 1)),
            y=exp_scores,
            mode='lines+markers',
            name='Experience Match',
            line=dict(color='#3b82f6', width=3),
            marker=dict(size=8)
        ))
        
        fig_exp_edu.add_trace(go.Scatter(
            x=list(range(1, len(edu_scores) + 1)),
            y=edu_scores,
            mode='lines+markers',
            name='Education Match',
            line=dict(color='#8b5cf6', width=3),
            marker=dict(size=8)
        ))
        
        fig_exp_edu.update_layout(
            title="Experience vs Education Match Across Recommendations",
            xaxis_title="Job Recommendation #",
            yaxis_title="Match Score (%)",
            height=350,
            margin=dict(l=20, r=20, t=40, b=20),
            plot_bgcolor='rgba(248,250,252,1)',
            showlegend=True
        )
        
        st.plotly_chart(fig_exp_edu, use_container_width=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Summary Statistics
    st.markdown("### 📋 Summary Statistics")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_score = sum([job['final_score'] for job in results['detailed_recommendations']]) / len(results['detailed_recommendations'])
        metric_card(label="Average Match", value=f"{avg_score:.1f}%")
    
    with col2:
        total_matched = sum([len(job.get('matched_skills', [])) for job in results['detailed_recommendations']])
        metric_card(label="Total Matched Skills", value=str(total_matched))
    
    with col3:
        total_missing = sum([len(job.get('missing_skills', [])) for job in results['detailed_recommendations']])
        metric_card(label="Total Missing Skills", value=str(total_missing))
    
    with col4:
        unique_clusters = len(set([job.get('cluster_domain', 'Unknown') for job in results['detailed_recommendations']]))
        metric_card(label="Unique Clusters", value=str(unique_clusters))
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Back to Results Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📊 Back to Results", use_container_width=True):
            st.session_state.current_page = "results"
            st.rerun()
