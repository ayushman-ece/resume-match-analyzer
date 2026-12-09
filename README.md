# 📄 AI Resume & Job Description Match Analyzer

**Python | NLP | Scikit-learn | Streamlit | TF-IDF | Cosine Similarity**

## 📌 Project Overview

The AI Resume & Job Description Match Analyzer is a Python-based application designed to help job seekers evaluate the relevance of their resumes against specific job descriptions.

It extracts text from PDF and DOCX documents, analyzes textual similarity using TF-IDF and cosine similarity, identifies matching and missing skills, and generates actionable resume improvement suggestions.

The application provides an interactive Streamlit dashboard for exploring the analysis results.

## 🎯 Objectives

- Extract text from PDF and DOCX resumes.
- Compare resumes with job descriptions.
- Calculate textual similarity.
- Identify relevant and missing skills.
- Analyze resume keyword coverage.
- Generate improvement suggestions.
- Export skill analysis reports.

## ⚙️ Features

- PDF resume extraction.
- DOCX resume extraction.
- Job description text input.
- Text preprocessing and normalization.
- TF-IDF vectorization.
- Cosine similarity calculation.
- Skill identification using keyword matching.
- Matched and missing skill analysis.
- Skill coverage percentage.
- Resume and job description word counts.
- Automated improvement suggestions.
- CSV report generation.
- Interactive Streamlit interface.

## 🧠 Workflow

1. Upload a resume in PDF or DOCX format.
2. Extract readable text from the document.
3. Enter the target job description.
4. Clean and normalize both text inputs.
5. Convert text into numerical TF-IDF vectors.
6. Calculate cosine similarity.
7. Identify known skills in both documents.
8. Compare matched and missing skills.
9. Generate improvement suggestions.
10. Export the skill analysis report.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Interactive web application |
| Pandas | Report generation and data handling |
| Scikit-learn | Text similarity analysis |
| TF-IDF | Text vectorization |
| Cosine Similarity | Document similarity calculation |
| PyPDF | PDF text extraction |
| Python-docx | DOCX text extraction |
| Regular Expressions | Text preprocessing and skill matching |

## 📊 Analysis Methodology

### TF-IDF Vectorization

Term Frequency–Inverse Document Frequency converts text into numerical feature vectors based on word importance.

### Cosine Similarity

Cosine similarity measures the similarity between the resume and job description vectors.

The result is displayed as a percentage.

### Skill Matching

The application uses a predefined skill dictionary to identify known technical and professional skills.

| Result | Description |
|---|---|
| Matched Skills | Skills detected in both documents |
| Missing Skills | Skills detected in the job description but not the resume |
| Skill Coverage | Percentage of known job-description skills found in the resume |

## 📈 Output Information

| Metric | Description |
|---|---|
| Text Similarity | TF-IDF cosine similarity |
| Skill Coverage | Percentage of matched known skills |
| Matched Skills | Common detected skills |
| Missing Skills | Job-related skills not detected in the resume |
| Word Count | Resume and job description length |

## 📁 Project Structure

```text
resume-match-analyzer/
│
├── app.py
├── analyzer.py
├── requirements.txt
├── sample_job_description.txt
├── README.md
└── .gitignore
```

## 📂 Generated Files

| File | Description |
|---|---|
| resume_match_report.csv | Matched and missing skill report |

## 🚀 Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/ayushman-ece/resume-match-analyzer.git
```

### 2. Open the project folder

```bash
cd resume-match-analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate on Windows

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## 🧪 Testing

1. Launch the application.
2. Upload a readable PDF or DOCX resume.
3. Open `sample_job_description.txt`.
4. Copy its contents into the job description field.
5. Click Analyze Resume.
6. Review the similarity score and skill coverage.
7. Check matched and missing skills.
8. Download the CSV report.

## 📚 Key Concepts Learned

- Natural Language Processing fundamentals
- Text preprocessing
- TF-IDF vectorization
- Cosine similarity
- Feature extraction
- Keyword-based skill matching
- PDF and DOCX parsing
- Scikit-learn
- Pandas data handling
- Modular Python development
- Streamlit application development
- CSV report generation

## ⚠️ Limitations

- Uses a predefined skill dictionary.
- Does not understand the full context of every skill or job requirement.
- Text similarity is not an official ATS score.
- Scanned PDFs without extractable text are not supported.
- Does not evaluate candidate experience quality.
- Does not predict interview selection or hiring probability.
- Results depend on the quality of the uploaded documents.

## 🔮 Future Improvements

- Expand the skill database.
- Add semantic similarity using sentence embeddings.
- Support scanned resumes using OCR.
- Extract education and work experience.
- Add job-specific resume recommendations.
- Introduce multiple resume comparison.
- Generate improved resume drafts.
- Add a downloadable PDF analysis report.
- Deploy with secure user authentication.

## 👨‍💻 Author

**Ayushman Tiwari**

GitHub: [@ayushman-ece](https://github.com/ayushman-ece)

⭐ If you find this project useful, consider giving the repository a star!