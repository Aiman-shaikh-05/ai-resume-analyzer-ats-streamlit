# AI Resume Analyzer

A comprehensive AI-powered resume analysis tool built with Streamlit for Computer Science and AI students. This application helps students analyze their resumes against specific job role requirements and provides detailed feedback on skill matches.

## 🎯 Project Overview

The AI Resume Analyzer is designed to help CSE-AI students evaluate their resumes against industry job requirements. Using advanced text processing and skill matching algorithms, the tool provides:

- **Resume Upload**: Support for PDF resume files
- **Job Role Matching**: Analysis against 4 different job roles
- **Skill Extraction**: Automatic detection of technical and soft skills
- **Match Scoring**: Percentage-based compatibility score
- **Gap Analysis**: Identification of missing required skills
- **Personalized Suggestions**: Recommendations for improvement

## ✨ Features

### Core Functionality
- **PDF Resume Processing**: Extract text from uploaded PDF resumes
- **Skill Detection**: Intelligent skill extraction from resume content
- **Job Role Analysis**: Compare skills against 4 different job profiles
- **Match Percentage**: Calculate compatibility score (0-100%)
- **Missing Skills**: Identify skills that need to be added
- **Visual Feedback**: Progress bars and skill tags for clear visualization

### Job Roles Supported
1. **Python Developer**: Backend development, APIs, databases
2. **Data Analyst**: Data processing, visualization, business intelligence
3. **AI/ML Intern**: Machine learning, deep learning, research skills
4. **Web Developer**: Frontend, backend, full-stack development

### User Interface
- **Modern Design**: Clean, responsive Streamlit interface
- **Interactive Elements**: Dropdown selectors, file uploaders
- **Real-time Analysis**: Instant feedback on resume uploads
- **Professional Styling**: Custom CSS for enhanced user experience

## 🛠️ Tech Stack

### Core Technologies
- **Python 3.8+**: Primary programming language
- **Streamlit**: Web framework for the user interface
- **pdfplumber**: PDF text extraction library
- **pandas**: Data manipulation and analysis

### Text Processing
- **Regular Expressions**: Text cleaning and pattern matching
- **String Processing**: Skill matching algorithms
- **Set Operations**: Efficient skill comparison

### Development Tools
- **requirements.txt**: Dependency management
- **Modular Architecture**: Clean separation of concerns
- **Error Handling**: Robust exception management

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone or Download the Project**
   ```bash
   # If using git
   git clone <repository-url>
   cd ai_resume_analyzer
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   streamlit run app.py
   ```

4. **Access the Application**
   - Open your browser and navigate to `http://localhost:8501`
   - The application will automatically open in your default browser

## 📖 Usage Guide

### Step 1: Upload Your Resume
1. Click on "Choose a PDF file" in the main interface
2. Select your resume PDF file (max 200MB)
3. Wait for the text extraction to complete

### Step 2: Select Job Role
1. Use the sidebar dropdown to select your target job role
2. View the required skills for the selected role
3. The system will automatically analyze your resume

### Step 3: Review Analysis Results
1. **Match Score**: View your compatibility percentage
2. **Extracted Skills**: See skills detected in your resume
3. **Missing Skills**: Identify skills you need to add
4. **Suggestions**: Get personalized improvement recommendations

### Step 4: Improve Your Resume
1. Review the missing skills list
2. Consider adding relevant skills to your resume
3. Re-upload to see improved match scores

## 📁 Project Structure

```
ai_resume_analyzer/
├── app.py              # Main Streamlit application
├── utils.py            # Utility functions for text processing
├── skills_data.py      # Comprehensive skills database
├── sample_job_roles.py # Job role requirements configuration
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
└── assets/            # Static assets folder (images, icons)
```

### File Descriptions

- **`app.py`**: Main application file with Streamlit UI components
- **`utils.py`**: Core functionality including PDF extraction and skill matching
- **`skills_data.py`**: Database of 100+ technical and soft skills
- **`sample_job_roles.py`**: Configuration for 4 different job role requirements
- **`requirements.txt`**: All required Python packages with versions
- **`README.md`**: Comprehensive project documentation
- **`assets/`**: Folder for images, icons, and other static files

## 🔧 Configuration

### Adding New Skills
Edit `skills_data.py` to add new skills to the database:

```python
SKILLS = [
    # ... existing skills
    "new_skill_1", "new_skill_2", "multi word skill"
]
```

### Adding New Job Roles
Edit `sample_job_roles.py` to add new job role configurations:

```python
JOB_ROLES = {
    # ... existing roles
    "New Job Role": [
        "required_skill_1", "required_skill_2", "required_skill_3"
    ]
}
```

## 🎨 Customization

### UI Customization
- Modify the CSS in `app.py` for styling changes
- Adjust column layouts and component positioning
- Customize color schemes and fonts

### Algorithm Customization
- Modify skill matching logic in `utils.py`
- Adjust scoring algorithms for different weightings
- Add fuzzy matching for skill detection

## 🚀 Future Improvements

### Planned Features
- [ ] **Resume Templates**: Generate optimized resume templates
- [ ] **Skill Recommendations**: AI-powered skill learning paths
- [ ] **Multiple File Formats**: Support for DOCX, TXT formats
- [ ] **Batch Processing**: Analyze multiple resumes at once
- [ ] **Export Reports**: Generate PDF analysis reports
- [ ] **Cloud Storage**: Save and compare multiple resume versions

### Advanced Features
- [ ] **NLP Enhancement**: Use spaCy for better skill extraction
- [ ] **Machine Learning**: Train models on successful resumes
- [ ] **Industry Analysis**: Compare against industry standards
- [ ] **Real-time Updates**: Live skill matching as you type
- [ ] **Mobile Optimization**: Enhanced mobile user experience

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Code Guidelines
- Follow PEP 8 Python style guidelines
- Add docstrings to all functions and classes
- Include error handling for edge cases
- Write clear, descriptive variable names
- Comment complex algorithms and logic

## 📊 Performance

### Optimization Features
- **Efficient Text Processing**: Optimized regex patterns
- **Memory Management**: Stream processing for large PDFs
- **Caching**: Skill matching results caching
- **Error Handling**: Graceful degradation on failures

### Scalability
- **Modular Design**: Easy to extend and maintain
- **Database Ready**: Can be extended with actual databases
- **API Integration**: Ready for backend API integration
- **Cloud Deployment**: Suitable for cloud hosting platforms

## 🐛 Troubleshooting

### Common Issues

**PDF Upload Fails**
- Ensure file is in PDF format
- Check file size (max 200MB)
- Verify file is not corrupted

**No Skills Detected**
- Check if resume contains technical skills
- Ensure skills are written clearly
- Try different PDF versions

**Low Match Score**
- Review missing skills list
- Consider adding relevant keywords
- Check skill formatting in resume

### Getting Help
- Check the FAQ section
- Review error messages carefully
- Ensure all dependencies are installed
- Verify Python version compatibility

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- **Streamlit Team**: For the excellent web framework
- **pdfplumber**: For reliable PDF text extraction
- **Python Community**: For amazing libraries and tools
- **Open Source Contributors**: For continuous improvements

## 📞 Contact

For questions, suggestions, or feedback:
- Create an issue on GitHub
- Submit a pull request for improvements
- Email: [your-email@example.com]

---

**Made with ❤️ for CSE-AI Students**

Transform your resume analysis experience with AI-powered insights!

