import streamlit as st
import os
from utils import extract_text_from_pdf, clean_text, extract_skills, calculate_match_score, get_missing_skills, calculate_ats_score, extract_skills_from_text, create_skills_chart, generate_pdf_report
from skills_data import SKILLS
from sample_job_roles import JOB_ROLES

# Set page config
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    /* Modern color palette */
    :root {
        --primary-color: #2563eb;
        --primary-hover: #1d4ed8;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
        --text-primary: #1f2937;
        --text-secondary: #6b7280;
        --bg-light: #f8fafc;
        --card-bg: #ffffff;
        --border-color: #e5e7eb;
    }
    
    /* Reset and base styles */
    .main-container {
        max-width: 1200px;
        margin: 0 auto;
        padding: 0 20px;
    }
    
    /* Hero section */
    .hero-section {
        text-align: center;
        padding: 40px 0 20px;
        margin-bottom: 30px;
    }
    
    .hero-title {
        font-size: 3rem;
        font-weight: 700;
        color: var(--primary-color);
        margin-bottom: 10px;
        letter-spacing: -0.02em;
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
        color: var(--text-secondary);
        margin-bottom: 0;
        font-weight: 500;
    }
    
    /* Modern metric cards */
    .metric-card {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
        transition: all 0.2s ease;
        margin-bottom: 16px;
    }
    
    .metric-card:hover {
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        transform: translateY(-1px);
    }
    
    .metric-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 16px;
    }
    
    .metric-title {
        font-size: 0.875rem;
        font-weight: 600;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: var(--primary-color);
        line-height: 1;
    }
    
    .metric-label {
        font-size: 0.875rem;
        color: var(--text-secondary);
        margin-top: 4px;
    }
    
    /* Progress bars */
    .custom-progress {
        height: 8px;
        background-color: #e5e7eb;
        border-radius: 999px;
        overflow: hidden;
        margin-top: 12px;
    }
    
    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, var(--primary-color), #60a5fa);
        border-radius: 999px;
        transition: width 0.3s ease;
    }
    
    /* Section containers */
    .section-container {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 24px;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
    }
    
    .section-title {
        font-size: 1.25rem;
        font-weight: 600;
        color: var(--text-primary);
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    
    .section-subtitle {
        font-size: 0.875rem;
        color: var(--text-secondary);
        margin-bottom: 20px;
    }
    
    /* Skill tags */
    .skill-tags-container {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 8px;
    }
    
    .skill-tag {
        display: inline-flex;
        align-items: center;
        padding: 6px 12px;
        background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%);
        color: #1e40af;
        border: 1px solid #bfdbfe;
        border-radius: 999px;
        font-size: 0.875rem;
        font-weight: 500;
        transition: all 0.2s ease;
    }
    
    .skill-tag:hover {
        transform: translateY(-1px);
        box-shadow: 0 2px 4px rgba(37, 99, 235, 0.2);
    }
    
    .missing-skill {
        display: inline-flex;
        align-items: center;
        padding: 6px 12px;
        background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%);
        color: #991b1b;
        border: 1px solid #fecaca;
        border-radius: 999px;
        font-size: 0.875rem;
        font-weight: 500;
        transition: all 0.2s ease;
    }
    
    .missing-skill:hover {
        transform: translateY(-1px);
        box-shadow: 0 2px 4px rgba(239, 68, 68, 0.2);
    }
    
    /* Upload area styling */
    .upload-container {
        border: 2px dashed #e5e7eb;
        border-radius: 12px;
        padding: 24px;
        text-align: center;
        transition: all 0.2s ease;
        background: #fafafa;
    }
    
    .upload-container:hover {
        border-color: var(--primary-color);
        background: #f0f7ff;
    }
    
    .upload-title {
        font-size: 1rem;
        font-weight: 600;
        color: var(--text-primary);
        margin-bottom: 8px;
    }
    
    .upload-subtitle {
        font-size: 0.875rem;
        color: var(--text-secondary);
        margin-bottom: 16px;
    }
    
    /* Sidebar styling */
    .sidebar-section {
        margin-bottom: 24px;
    }
    
    .sidebar-title {
        font-size: 1rem;
        font-weight: 600;
        color: var(--text-primary);
        margin-bottom: 12px;
        padding-bottom: 8px;
        border-bottom: 2px solid var(--border-color);
    }
    
    .skill-list {
        list-style: none;
        padding: 0;
        margin: 0;
    }
    
    .skill-list li {
        padding: 8px 12px;
        background: var(--bg-light);
        border-radius: 8px;
        margin-bottom: 8px;
        border: 1px solid var(--border-color);
        font-size: 0.875rem;
        color: var(--text-primary);
        transition: all 0.2s ease;
    }
    
    .skill-list li:hover {
        background: #f1f5f9;
        border-color: #e2e8f0;
    }
    
    /* Suggestions styling */
    .suggestion-box {
        background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
        border: 1px solid #bbf7d0;
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 16px;
    }
    
    .suggestion-box.warning {
        background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
        border-color: #fde68a;
    }
    
    .suggestion-box.error {
        background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%);
        border-color: #fecaca;
    }
    
    .suggestion-title {
        font-weight: 600;
        margin-bottom: 8px;
        font-size: 0.875rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .suggestion-content {
        font-size: 0.875rem;
        color: var(--text-primary);
        line-height: 1.5;
    }
    
    /* Chart container */
    .chart-container {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 16px;
        padding: 20px;
        margin-top: 16px;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary-color), #60a5fa);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 24px;
        font-weight: 600;
        font-size: 0.875rem;
        box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.3);
        transition: all 0.2s ease;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, var(--primary-hover), #3b82f6);
        transform: translateY(-1px);
        box-shadow: 0 6px 8px -2px rgba(37, 99, 235, 0.4);
    }
    
    .stButton > button:active {
        transform: translateY(0);
    }
    
    /* File uploader styling */
    .stFileUploader {
        border-radius: 12px;
        border: 2px dashed #e5e7eb;
        padding: 20px;
        background: #fafafa;
    }
    
    /* Info boxes */
    .stAlert {
        border-radius: 12px;
        border: 1px solid var(--border-color);
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 2rem;
        }
        
        .metric-value {
            font-size: 2rem;
        }
        
        .section-container {
            padding: 16px;
        }
        
        .skill-tag, .missing-skill {
            font-size: 0.75rem;
            padding: 4px 8px;
        }
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Hero Section
    st.markdown("""
    <div class="hero-section">
        <h1 class="hero-title">📄 AI Resume Analyzer</h1>
        <p class="hero-subtitle">Analyze your resume against job requirements using AI</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar for job role selection
    st.sidebar.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.sidebar.markdown('<h3 class="sidebar-title">Job Role Selection</h3>', unsafe_allow_html=True)
    st.sidebar.markdown("Select a job role to analyze your resume against:")
    
    selected_role = st.sidebar.selectbox(
        "Choose Job Role",
        options=list(JOB_ROLES.keys()),
        index=0
    )
    
    # Display required skills for selected role
    st.sidebar.markdown('<h4 class="sidebar-title">Required Skills</h4>', unsafe_allow_html=True)
    required_skills = JOB_ROLES[selected_role]
    st.sidebar.markdown('<ul class="skill-list">', unsafe_allow_html=True)
    for skill in required_skills:
        st.sidebar.markdown(f'<li>{skill}</li>', unsafe_allow_html=True)
    st.sidebar.markdown('</ul>', unsafe_allow_html=True)
    st.sidebar.markdown('</div>', unsafe_allow_html=True)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upload Section
        st.markdown('<div class="section-container">', unsafe_allow_html=True)
        st.markdown('<h2 class="section-title">📄 Resume & Job Description</h2>', unsafe_allow_html=True)
        st.markdown('<p class="section-subtitle">Upload your resume and optional job description for analysis</p>', unsafe_allow_html=True)
        
        # Resume Upload
        st.markdown('<div class="upload-container">', unsafe_allow_html=True)
        st.markdown('<h4 class="upload-title">Upload Your Resume</h4>', unsafe_allow_html=True)
        st.markdown('<p class="upload-subtitle">Choose a PDF file to analyze</p>', unsafe_allow_html=True)
        uploaded_file = st.file_uploader(
            "Resume PDF",
            type=["pdf"],
            label_visibility="collapsed",
            help="Upload your resume in PDF format"
        )
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Job Description Upload
        st.markdown('<div class="upload-container" style="margin-top: 20px;">', unsafe_allow_html=True)
        st.markdown('<h4 class="upload-title">Upload Job Description (Optional)</h4>', unsafe_allow_html=True)
        st.markdown('<p class="upload-subtitle">Upload job description to compare skills</p>', unsafe_allow_html=True)
        job_description_file = st.file_uploader(
            "Job Description PDF",
            type=["pdf"],
            label_visibility="collapsed",
            help="Upload job description to compare skills (optional)"
        )
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        if uploaded_file is not None:
            # Extract text from PDF
            with st.spinner("Extracting text from PDF..."):
                resume_text = extract_text_from_pdf(uploaded_file)
                cleaned_text = clean_text(resume_text)
                extracted_skills = extract_skills(cleaned_text)
            
            # Calculate match score
            required_skills = JOB_ROLES[selected_role]
            match_score = calculate_match_score(extracted_skills, required_skills)
            missing_skills = get_missing_skills(extracted_skills, required_skills)
            
            # Calculate ATS score
            ats_score = calculate_ats_score(cleaned_text, extracted_skills, required_skills)
            
            # Job Description Analysis (if uploaded)
            jd_skills = []
            jd_match_score = 0
            if job_description_file is not None:
                with st.spinner("Analyzing job description..."):
                    jd_text = extract_text_from_pdf(job_description_file)
                    cleaned_jd_text = clean_text(jd_text)
                    jd_skills = extract_skills_from_text(cleaned_jd_text)
                    
                    if jd_skills:
                        jd_match_score = calculate_match_score(extracted_skills, jd_skills)
            
            # Analysis Results Section
            st.markdown('<div class="section-container">', unsafe_allow_html=True)
            st.markdown('<h2 class="section-title">📊 Analysis Results</h2>', unsafe_allow_html=True)
            
            # Score Cards
            score_col1, score_col2 = st.columns(2)
            
            with score_col1:
                st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                st.markdown('<div class="metric-header">', unsafe_allow_html=True)
                st.markdown('<span class="metric-title">Match Score</span>', unsafe_allow_html=True)
                st.markdown(f'<span class="metric-label">{selected_role}</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="metric-value">{match_score}%</div>', unsafe_allow_html=True)
                st.markdown('<div class="custom-progress">', unsafe_allow_html=True)
                st.markdown(f'<div class="progress-fill" style="width: {match_score}%"></div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
            with score_col2:
                st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                st.markdown('<div class="metric-header">', unsafe_allow_html=True)
                st.markdown('<span class="metric-title">ATS Score</span>', unsafe_allow_html=True)
                st.markdown('<span class="metric-label">Resume Optimization</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="metric-value">{ats_score}%</div>', unsafe_allow_html=True)
                st.markdown('<div class="custom-progress">', unsafe_allow_html=True)
                st.markdown(f'<div class="progress-fill" style="width: {ats_score}%"></div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Job Description Match Score (if JD was uploaded)
            if job_description_file is not None and jd_skills:
                st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                st.markdown('<div class="metric-header">', unsafe_allow_html=True)
                st.markdown('<span class="metric-title">JD Match Score</span>', unsafe_allow_html=True)
                st.markdown('<span class="metric-label">Job Description</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="metric-value">{jd_match_score}%</div>', unsafe_allow_html=True)
                st.markdown('<div class="custom-progress">', unsafe_allow_html=True)
                st.markdown(f'<div class="progress-fill" style="width: {jd_match_score}%"></div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Skills Section
            st.markdown('<div class="section-container">', unsafe_allow_html=True)
            st.markdown('<h2 class="section-title">🎯 Skills Analysis</h2>', unsafe_allow_html=True)
            
            # Extracted Skills
            st.markdown('<h3 style="margin-bottom: 12px; color: var(--text-primary);">Extracted Skills</h3>', unsafe_allow_html=True)
            if extracted_skills:
                st.markdown('<div class="skill-tags-container">', unsafe_allow_html=True)
                for skill in extracted_skills:
                    st.markdown(f'<span class="skill-tag">✓ {skill}</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.info("No skills detected in your resume. Please ensure your resume contains relevant technical skills.")
            
            # Missing Skills
            st.markdown('<h3 style="margin: 24px 0 12px 0; color: var(--text-primary);">Missing Skills</h3>', unsafe_allow_html=True)
            if missing_skills:
                st.markdown('<div class="skill-tags-container">', unsafe_allow_html=True)
                for skill in missing_skills:
                    st.markdown(f'<span class="missing-skill">✗ {skill}</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.success("🎉 Great! You have all the required skills for this role.")
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Job Description Skills
            if job_description_file is not None and jd_skills:
                st.markdown('<div class="section-container">', unsafe_allow_html=True)
                st.markdown('<h2 class="section-title">📋 Job Description Skills</h2>', unsafe_allow_html=True)
                st.markdown('<div class="skill-tags-container">', unsafe_allow_html=True)
                for skill in jd_skills:
                    st.markdown(f'<span class="skill-tag">📄 {skill}</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Chart Section
            st.markdown('<div class="section-container">', unsafe_allow_html=True)
            st.markdown('<h2 class="section-title">📈 Skills Visualization</h2>', unsafe_allow_html=True)
            matched_count = len(extracted_skills)
            missing_count = len(missing_skills)
            fig = create_skills_chart(matched_count, missing_count)
            st.pyplot(fig)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # PDF Report Download
            st.subheader("Download Analysis Report")
            if st.button("Download PDF Report", key="download_report"):
                with st.spinner("Generating PDF report..."):
                    # Generate suggestions list for PDF
                    pdf_suggestions = []
                    if len(extracted_skills) < 5:
                        pdf_suggestions.append("Add more technical skills to your resume")
                    
                    if len(cleaned_text.split()) < 200:
                        pdf_suggestions.append("Increase resume length with more details")
                    
                    if missing_skills:
                        pdf_suggestions.append("Include more job-specific skills")
                    
                    if len(pdf_suggestions) == 0:
                        pdf_suggestions.append("Consider adding certifications or projects")
                        pdf_suggestions.append("Include more specific technical details")
                    
                    # Generate PDF report
                    pdf_buffer = generate_pdf_report(
                        selected_role=selected_role,
                        match_score=match_score,
                        ats_score=ats_score,
                        extracted_skills=extracted_skills,
                        missing_skills=missing_skills,
                        suggestions=pdf_suggestions
                    )
                    
                    # Download button for the PDF
                    st.download_button(
                        label="Click here to download your PDF report",
                        data=pdf_buffer,
                        file_name="resume_analysis_report.pdf",
                        mime="application/pdf",
                        key="pdf_download_button"
                    )
    
    with col2:
        # Job Role Details Section
        st.markdown('<div class="section-container">', unsafe_allow_html=True)
        st.markdown('<h2 class="section-title">💼 Job Role Details</h2>', unsafe_allow_html=True)
        
        st.markdown(f"**Selected Role:** {selected_role}")
        st.markdown(f"**Required Skills:** {len(required_skills)}")
        
        # Required skills display
        st.markdown('<h3 style="margin: 20px 0 12px 0; color: var(--text-primary);">Required Skills</h3>', unsafe_allow_html=True)
        st.markdown('<div class="skill-tags-container">', unsafe_allow_html=True)
        for skill in required_skills:
            st.markdown(f'<span class="skill-tag">📋 {skill}</span>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Suggestions Section
        if uploaded_file is not None:
            st.markdown('<div class="section-container">', unsafe_allow_html=True)
            st.markdown('<h2 class="section-title">💡 Resume Suggestions</h2>', unsafe_allow_html=True)
            
            # ATS Score based suggestions
            if ats_score >= 80:
                st.markdown('<div class="suggestion-box">', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-title">ATS Score Feedback</div>', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-content">Excellent ATS score! Your resume is well-optimized.</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            elif ats_score >= 60:
                st.markdown('<div class="suggestion-box warning">', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-title">ATS Score Feedback</div>', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-content">Good ATS score with room for improvement.</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="suggestion-box error">', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-title">ATS Score Feedback</div>', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-content">Low ATS score. Consider these improvements:</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Specific suggestions based on analysis
            suggestions = []
            
            if len(extracted_skills) < 5:
                suggestions.append("Add more technical skills to your resume")
            
            if len(cleaned_text.split()) < 200:
                suggestions.append("Increase resume length with more details")
            
            if missing_skills:
                suggestions.append("Include more job-specific skills")
            
            if len(suggestions) == 0:
                suggestions.append("Consider adding certifications or projects")
                suggestions.append("Include more specific technical details")
            
            # Match Score feedback
            if match_score >= 80:
                st.markdown('<div class="suggestion-box">', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-title">Match Score Feedback</div>', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-content">Excellent match! Your resume is well-suited for this role.</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            elif match_score >= 60:
                st.markdown('<div class="suggestion-box warning">', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-title">Match Score Feedback</div>', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-content">Good match with some areas for improvement.</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="suggestion-box error">', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-title">Match Score Feedback</div>', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-content">Low match score. Consider adding more relevant skills.</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Detailed suggestions
            st.markdown('<h3 style="margin: 20px 0 12px 0; color: var(--text-primary);">Improvement Suggestions</h3>', unsafe_allow_html=True)
            for suggestion in suggestions:
                st.markdown(f'<div class="suggestion-box" style="margin-bottom: 8px;">', unsafe_allow_html=True)
                st.markdown(f'<div class="suggestion-content">• {suggestion}</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Missing skills suggestions
            if missing_skills:
                st.markdown('<h3 style="margin: 20px 0 12px 0; color: var(--text-primary);">Skills to Add</h3>', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-box">', unsafe_allow_html=True)
                st.markdown('<div class="suggestion-content">', unsafe_allow_html=True)
                st.markdown("**To improve your match score, consider adding these skills to your resume:**")
                for skill in missing_skills[:5]:  # Show top 5 missing skills
                    st.markdown(f"• {skill}")
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()