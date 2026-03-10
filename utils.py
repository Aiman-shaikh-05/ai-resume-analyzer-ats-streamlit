import re
import pdfplumber
from skills_data import SKILLS
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from io import BytesIO

def extract_text_from_pdf(uploaded_file):
    """
    Extract text from uploaded PDF file.
    
    Args:
        uploaded_file: Streamlit uploaded file object
        
    Returns:
        str: Extracted text from PDF
    """
    text = ""
    try:
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return ""
    
    return text

def clean_text(text):
    """
    Clean and normalize text for better processing.
    
    Args:
        text (str): Raw text from PDF
        
    Returns:
        str: Cleaned text
    """
    if not text:
        return ""
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove extra whitespace and newlines
    text = re.sub(r'\s+', ' ', text)
    
    # Remove special characters but keep alphanumeric and spaces
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    
    # Remove extra spaces again after cleaning
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def extract_skills(text):
    """
    Extract skills from cleaned text by matching against known skills.
    
    Args:
        text (str): Cleaned text from resume
        
    Returns:
        list: List of skills found in the text
    """
    if not text:
        return []
    
    found_skills = []
    
    # Convert text to set of words for faster lookup
    text_words = set(text.split())
    
    # Check each skill in our skills database
    for skill in SKILLS:
        skill_lower = skill.lower()
        skill_words = skill_lower.split()
        
        # Check if skill is present in text
        if len(skill_words) == 1:
            # Single word skill
            if skill_lower in text_words:
                found_skills.append(skill)
        else:
            # Multi-word skill - check if all words are present
            if all(word in text_words for word in skill_words):
                found_skills.append(skill)
    
    # Remove duplicates and sort
    found_skills = list(set(found_skills))
    found_skills.sort()
    
    return found_skills

def calculate_match_score(resume_skills, job_skills):
    """
    Calculate match score between resume skills and job requirements.
    
    Args:
        resume_skills (list): Skills extracted from resume
        job_skills (list): Required skills for the job role
        
    Returns:
        int: Match score percentage (0-100)
    """
    if not job_skills:
        return 0
    
    # Convert to sets for easier comparison
    resume_set = set(skill.lower() for skill in resume_skills)
    job_set = set(skill.lower() for skill in job_skills)
    
    # Count matches
    matches = 0
    for job_skill in job_set:
        if job_skill in resume_set:
            matches += 1
    
    # Calculate percentage
    match_percentage = (matches / len(job_set)) * 100
    
    return round(match_percentage)

def get_missing_skills(resume_skills, job_skills):
    """
    Get list of skills that are required but missing from resume.
    
    Args:
        resume_skills (list): Skills extracted from resume
        job_skills (list): Required skills for the job role
        
    Returns:
        list: List of missing skills
    """
    resume_set = set(skill.lower() for skill in resume_skills)
    job_set = set(skill.lower() for skill in job_skills)
    
    missing_skills = []
    for job_skill in job_set:
        if job_skill not in resume_set:
            # Find the original case from job_skills
            for original_skill in job_skills:
                if original_skill.lower() == job_skill:
                    missing_skills.append(original_skill)
                    break
    
    return sorted(missing_skills)

def calculate_ats_score(resume_text, resume_skills, job_skills):
    """
    Calculate ATS (Applicant Tracking System) score for the resume.
    
    Args:
        resume_text (str): Cleaned text from resume
        resume_skills (list): Skills extracted from resume
        job_skills (list): Required skills for the job role
        
    Returns:
        int: ATS score percentage (0-100)
    """
    if not resume_text:
        return 0
    
    # Component 1: Resume Length Score (25% weight)
    word_count = len(resume_text.split())
    length_score = 0
    if word_count >= 300:  # Good length
        length_score = 25
    elif word_count >= 200:  # Medium length
        length_score = 15
    elif word_count >= 100:  # Short but acceptable
        length_score = 5
    # Very short resumes get 0 for this component
    
    # Component 2: Skills Count Score (25% weight)
    skills_count = len(resume_skills)
    skills_score = 0
    if skills_count >= 15:  # Many skills
        skills_score = 25
    elif skills_count >= 10:  # Good number of skills
        skills_score = 20
    elif skills_count >= 5:   # Some skills
        skills_score = 10
    elif skills_count >= 2:   # Few skills
        skills_score = 5
    # No skills detected
    
    # Component 3: Job Match Score (50% weight)
    # This is the existing match score calculation
    if not job_skills:
        match_score = 0
    else:
        resume_set = set(skill.lower() for skill in resume_skills)
        job_set = set(skill.lower() for skill in job_skills)
        
        matches = 0
        for job_skill in job_set:
            if job_skill in resume_set:
                matches += 1
        
        match_score = (matches / len(job_set)) * 50  # 50% weight
    
    # Total ATS score
    total_score = length_score + skills_score + match_score
    
    return round(total_score)

def extract_skills_from_text(text):
    """
    Extract skills from any text (resume or job description).
    
    Args:
        text (str): Cleaned text to extract skills from
        
    Returns:
        list: List of skills found in the text
    """
    if not text:
        return []
    
    found_skills = []
    
    # Convert text to set of words for faster lookup
    text_words = set(text.split())
    
    # Check each skill in our skills database
    for skill in SKILLS:
        skill_lower = skill.lower()
        skill_words = skill_lower.split()
        
        # Check if skill is present in text
        if len(skill_words) == 1:
            # Single word skill
            if skill_lower in text_words:
                found_skills.append(skill)
        else:
            # Multi-word skill - check if all words are present
            if all(word in text_words for word in skill_words):
                found_skills.append(skill)
    
    # Remove duplicates and sort
    found_skills = list(set(found_skills))
    found_skills.sort()
    
    return found_skills

def create_skills_chart(matched_count, missing_count):
    """
    Create a simple matplotlib chart showing matched vs missing skills.
    
    Args:
        matched_count (int): Number of matched skills
        missing_count (int): Number of missing skills
        
    Returns:
        matplotlib.figure.Figure: Chart figure
    """
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Data for chart
    categories = ['Matched Skills', 'Missing Skills']
    values = [matched_count, missing_count]
    colors = ['#2E7D32', '#c62828']
    
    # Create bar chart
    bars = ax.bar(categories, values, color=colors, alpha=0.8)
    
    # Customize chart
    ax.set_title('Skills Analysis', fontsize=16, fontweight='bold', pad=20)
    ax.set_ylabel('Number of Skills', fontsize=12)
    ax.set_ylim(0, max(values) + 2 if values else 2)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        if height > 0:
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                   f'{int(height)}', ha='center', va='bottom', fontweight='bold')
    
    # Remove top and right spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Add grid
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    
    plt.tight_layout()
    return fig

def generate_pdf_report(selected_role, match_score, ats_score, extracted_skills, missing_skills, suggestions):
    """
    Generate a PDF report containing the resume analysis results.
    
    Args:
        selected_role (str): Selected job role
        match_score (int): Match score percentage
        ats_score (int): ATS score percentage
        extracted_skills (list): Skills extracted from resume
        missing_skills (list): Missing skills
        suggestions (list): Resume suggestions
        
    Returns:
        BytesIO: PDF file in memory
    """
    # Create a BytesIO buffer to hold the PDF
    buffer = BytesIO()
    
    # Create the PDF document
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=30, leftMargin=30, topMargin=30, bottomMargin=30)
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=1,  # Center alignment
        textColor=colors.HexColor('#1E88E5')
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=12,
        textColor=colors.HexColor('#333333')
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=12,
        leading=16,
        spaceAfter=8
    )
    
    # Elements to add to the PDF
    elements = []
    
    # Title
    elements.append(Paragraph("AI Resume Analysis Report", title_style))
    elements.append(Spacer(1, 12))
    
    # Analysis Summary
    elements.append(Paragraph("Analysis Summary", heading_style))
    
    # Create summary table
    summary_data = [
        ['Job Role', selected_role],
        ['Match Score', f"{match_score}%"],
        ['ATS Score', f"{ats_score}%"],
        ['Extracted Skills', str(len(extracted_skills))],
        ['Missing Skills', str(len(missing_skills))]
    ]
    
    summary_table = Table(summary_data, colWidths=[2*inch, 4*inch])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E88E5')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f0f2f6')),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cccccc')),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 12),
        ('PADDING', (0, 1), (-1, -1), 8),
    ]))
    
    elements.append(summary_table)
    elements.append(Spacer(1, 20))
    
    # Extracted Skills Section
    elements.append(Paragraph("Extracted Skills", heading_style))
    if extracted_skills:
        skills_text = ", ".join(extracted_skills)
        elements.append(Paragraph(f"<b>Skills Found:</b> {skills_text}", normal_style))
    else:
        elements.append(Paragraph("No skills were detected in your resume.", normal_style))
    elements.append(Spacer(1, 12))
    
    # Missing Skills Section
    elements.append(Paragraph("Missing Skills", heading_style))
    if missing_skills:
        missing_text = ", ".join(missing_skills)
        elements.append(Paragraph(f"<b>Skills to Add:</b> {missing_text}", normal_style))
    else:
        elements.append(Paragraph("Congratulations! You have all the required skills for this role.", normal_style))
    elements.append(Spacer(1, 12))
    
    # Suggestions Section
    elements.append(Paragraph("Resume Suggestions", heading_style))
    if suggestions:
        for suggestion in suggestions:
            elements.append(Paragraph(f"• {suggestion}", normal_style))
    else:
        elements.append(Paragraph("Your resume is well-optimized. Keep up the good work!", normal_style))
    elements.append(Spacer(1, 20))
    
    # Footer
    elements.append(Paragraph("Generated by AI Resume Analyzer", styles['Italic']))
    elements.append(Paragraph("For CSE-AI Students", styles['Italic']))
    
    # Build the PDF
    doc.build(elements)
    
    # Reset buffer position to beginning
    buffer.seek(0)
    
    return buffer
