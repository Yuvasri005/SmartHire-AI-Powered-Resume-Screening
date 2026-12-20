"""
SmartHire Download Page Module
Professional download section for reports in multiple formats
"""

import streamlit as st
import pandas as pd
import json
from datetime import datetime
from io import StringIO, BytesIO
from ui_components import (
    render_custom_css, card, metric_card, badge, divider
)


def render_download_page():
    """Render the professional download page."""
    # Apply custom CSS
    render_custom_css()
    
    # Check if results exist
    if 'results' not in st.session_state:
        st.error("No results available. Please upload and process a resume first.")
        return
    
    results = st.session_state.results
    download_format = st.session_state.get('download_format', 'pdf')
    
    st.markdown("# 📥 Download Reports")
    st.markdown("Export your analysis results in your preferred format.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Summary Card
    st.markdown("### 📋 Report Summary")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        metric_card(label="Category", value=results['category'])
    
    with col2:
        metric_card(label="Top Score", value=f"{results['top_score']:.1f}%")
    
    with col3:
        metric_card(label="Jobs Found", value=str(len(results['detailed_recommendations'])))
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Download Options
    st.markdown("### 📄 Available Formats")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        card(
            title="PDF Report",
            content="Professional formatted PDF with complete analysis, charts, and recommendations.",
            icon="📄"
        )
        if st.button("Download PDF", use_container_width=True, key="pdf_btn"):
            st.info("PDF generation requires additional libraries. Downloading as text report instead.")
            generate_text_report()
    
    with col2:
        card(
            title="CSV Data",
            content="Raw data in CSV format for spreadsheet analysis and reporting.",
            icon="📊"
        )
        if st.button("Download CSV", use_container_width=True, key="csv_btn"):
            generate_csv_report(results)
    
    with col3:
        card(
            title="JSON Data",
            content="Complete data in JSON format for developers and API integration.",
            icon="🔧"
        )
        if st.button("Download JSON", use_container_width=True, key="json_btn"):
            generate_json_report(results)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Report Preview
    st.markdown("### 👁️ Report Preview")
    st.markdown("<br>", unsafe_allow_html=True)
    
    with st.expander("Click to preview report content"):
        st.markdown("#### SmartHire AI Resume Analysis Report")
        st.markdown(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        st.markdown(f"**Resume:** {results['filename']}")
        st.markdown(f"**Category:** {results['category']}")
        st.markdown("---")
        
        st.markdown("##### Overall Performance")
        st.markdown(f"- **Best Match Score:** {results['top_score']:.1f}%")
        st.markdown(f"- **Jobs Analyzed:** {len(results['detailed_recommendations'])}")
        st.markdown(f"- **Characters Extracted:** {results['char_count']}")
        st.markdown("---")
        
        st.markdown("##### Top Job Recommendations")
        for i, job in enumerate(results['detailed_recommendations'][:3], 1):
            st.markdown(f"**{i}. {job['title']}** at {job['company']}")
            st.markdown(f"   - Match Score: {job['final_score']:.1f}% ({job['fit_label']})")
            st.markdown(f"   - Location: {job['location']}")
            st.markdown(f"   - Cluster: {job['cluster_domain']}")
            st.markdown(f"   - Matched Skills: {', '.join(job['matched_skills'][:5])}")
            st.markdown(f"   - Missing Skills: {', '.join(job['missing_skills'][:5])}")
            st.markdown("---")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Back Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📊 Back to Results", use_container_width=True):
            st.session_state.current_page = "results"
            st.rerun()


def generate_csv_report(results):
    """Generate and download CSV report."""
    try:
        # Create DataFrame from recommendations
        df_data = []
        for job in results['detailed_recommendations']:
            df_data.append({
                'Job Title': job['title'],
                'Company': job['company'],
                'Location': job['location'],
                'Industry': job['industry'],
                'Match Score': job['final_score'],
                'Fit Label': job['fit_label'],
                'Skills Score': job['skills_score'],
                'Experience Score': job['experience_score'],
                'Education Score': job['education_score'],
                'Matched Skills': ', '.join(job['matched_skills']),
                'Missing Skills': ', '.join(job['missing_skills']),
                'Required Experience': job['experience'],
                'Required Education': job['education'],
                'Candidate Experience': job['candidate_experience'],
                'Candidate Education': job['candidate_education'],
                'Cluster': job['cluster_domain']
            })
        
        df = pd.DataFrame(df_data)
        
        # Convert to CSV
        csv = df.to_csv(index=False)
        
        # Create download button
        st.download_button(
            label="📥 Download CSV File",
            data=csv,
            file_name=f"smarthire_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True
        )
        
        st.success("✓ CSV report generated successfully!")
        
    except Exception as e:
        st.error(f"Failed to generate CSV report: {e}")


def generate_json_report(results):
    """Generate and download JSON report."""
    try:
        # Create comprehensive JSON structure
        report_data = {
            'metadata': {
                'generated_at': datetime.now().isoformat(),
                'filename': results['filename'],
                'category': results['category'],
                'character_count': results['char_count'],
                'top_score': results['top_score']
            },
            'recommendations': results['detailed_recommendations'],
            'summary': {
                'total_jobs': len(results['detailed_recommendations']),
                'average_score': sum([j['final_score'] for j in results['detailed_recommendations']]) / len(results['detailed_recommendations']),
                'total_matched_skills': sum([len(j['matched_skills']) for j in results['detailed_recommendations']]),
                'total_missing_skills': sum([len(j['missing_skills']) for j in results['detailed_recommendations']])
            }
        }
        
        # Convert to JSON
        json_str = json.dumps(report_data, indent=2, default=str)
        
        # Create download button
        st.download_button(
            label="📥 Download JSON File",
            data=json_str,
            file_name=f"smarthire_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )
        
        st.success("✓ JSON report generated successfully!")
        
    except Exception as e:
        st.error(f"Failed to generate JSON report: {e}")


def generate_text_report():
    """Generate and download text report."""
    try:
        results = st.session_state.results
        
        # Create text report
        report_lines = [
            "=" * 60,
            "SmartHire AI Resume Analysis Report",
            "=" * 60,
            f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Resume: {results['filename']}",
            f"Category: {results['category']}",
            "",
            "-" * 60,
            "OVERALL PERFORMANCE",
            "-" * 60,
            f"Best Match Score: {results['top_score']:.1f}%",
            f"Jobs Analyzed: {len(results['detailed_recommendations'])}",
            f"Characters Extracted: {results['char_count']}",
            "",
            "-" * 60,
            "TOP JOB RECOMMENDATIONS",
            "-" * 60,
        ]
        
        for i, job in enumerate(results['detailed_recommendations'], 1):
            report_lines.extend([
                f"\n{i}. {job['title']} at {job['company']}",
                f"   Match Score: {job['final_score']:.1f}% ({job['fit_label']})",
                f"   Location: {job['location']}",
                f"   Cluster: {job['cluster_domain']}",
                f"   Matched Skills: {', '.join(job['matched_skills'][:5])}",
                f"   Missing Skills: {', '.join(job['missing_skills'][:5])}",
                f"   Experience Required: {job['experience']}",
                f"   Education Required: {job['education']}",
            ])
        
        report_lines.extend([
            "",
            "=" * 60,
            "End of Report",
            "=" * 60
        ])
        
        report_text = "\n".join(report_lines)
        
        # Create download button
        st.download_button(
            label="📥 Download Text Report",
            data=report_text,
            file_name=f"smarthire_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )
        
        st.success("✓ Text report generated successfully!")
        
    except Exception as e:
        st.error(f"Failed to generate text report: {e}")
