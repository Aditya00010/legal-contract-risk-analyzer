# AI Legal Contract Risk Analyzer

AI-powered legal contract analysis platform built using Machine Learning, NLP, and explainable risk scoring to detect risky clauses, missing legal protections, and contract vulnerabilities from PDF documents.

---

## Overview

Legal contracts are often difficult to understand for students, freelancers, employees, and startup founders. Important risks may exist inside clauses related to termination, liability, confidentiality, payment obligations, and jurisdiction.

This project simplifies legal contract review by automatically extracting text from uploaded PDF contracts, classifying legal clauses using machine learning, and generating an explainable contract risk analysis report.

The system combines:
- Machine Learning clause classification
- NLP-based text processing
- Rule-based legal reasoning
- Explainable risk scoring
- PDF report generation

---

# Features

## Contract Analysis
- Upload and analyze one or multiple contract PDFs
- Extract legal text from documents
- Detect important legal clauses
- Identify missing contract protections
- Highlight high-risk legal language

## AI + NLP Pipeline
- TF-IDF vectorization for text representation
- Machine learning-based clause classification
- Sentence-level legal clause detection
- Confidence score generation
- Explainable risk evidence extraction

## Risk Detection Engine
- Detect unilateral termination clauses
- Identify missing confidentiality terms
- Detect liability imbalance
- Identify weak payment protections
- Detect jurisdiction ambiguity
- Rule-based legal pattern analysis

## Interactive Dashboard
- Risk score visualization
- Clause-level evidence display
- Risk severity filtering
- Multi-contract comparison
- Explainable analysis tabs
- Downloadable PDF reports

---

# Screenshots

## Home Page

![Home Page](./screenshots/home.png)

---

## Risk Analysis Dashboard

![Dashboard](./screenshots/dashboard.png)

---

## Clause Analysis

![Clause Analysis](./screenshots/clause-analysis.png)

---

# System Workflow

```text
User Uploads Contract PDF
            ↓
PDF Text Extraction
            ↓
Sentence Segmentation
            ↓
TF-IDF Feature Vectorization
            ↓
ML Clause Classification
            ↓
Rule-Based Risk Analysis
            ↓
Risk Score Calculation
            ↓
Evidence + Suggestions Generation
            ↓
Dashboard & PDF Report Output
```

---

# Tech Stack

| Category | Technology |
|---|---|
| Language | Python |
| Frontend | Streamlit |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF Vectorization |
| ML Algorithm | Logistic Regression |
| PDF Processing | pdfplumber |
| Data Processing | Pandas |
| Report Generation | FPDF |

---

# How It Works

1. The user uploads a legal contract PDF.
2. The application extracts text using `pdfplumber`.
3. Contract text is divided into sentences.
4. TF-IDF converts text into numerical vectors.
5. A trained machine learning model classifies clause types.
6. The rule-based risk engine checks for risky legal patterns.
7. Missing clauses and advanced legal issues are detected.
8. The application generates:
   - Risk score
   - Risk evidence
   - Clause explanations
   - Suggestions
   - PDF report

---

# Risk Score Logic

The contract score starts at **100** and penalties are applied based on detected issues.

| Risk Factor | Penalty |
|---|---|
| Missing required clause | -10 |
| High-risk legal pattern | -8 |
| Advanced legal issue | -4 |

The final score is normalized between **0 and 100**.

---

# Example Risk Detection

## Termination Clause — High Risk

### Reason
Unilateral or unclear termination rights detected.

### Suggestion
Ensure both parties have mutual termination rights with a defined notice period.

### Evidence
> "Employer may terminate Employee immediately without severance."

---

# Project Structure

```text
legal-contract-risk-analyzer/
│
├── app/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── clause_model.pkl
│   └── vectorizer.pkl
│
├── notebooks/
│
├── reports/
│
├── screenshots/
│
├── src/
│   └── risk_engine.py
│
├── requirements.txt
├── requirements-app.txt
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/Aditya00010/legal-contract-risk-analyzer.git
cd legal-contract-risk-analyzer
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

For lightweight deployment:

```bash
pip install -r requirements-app.txt
```

---

# Run the Application

```bash
python -m streamlit run app/app.py
```

---

# Use Cases

- Employment contract screening
- NDA risk analysis
- Freelancer agreement validation
- Vendor contract comparison
- Startup legal document review
- Educational LegalTech demonstrations

---

# Resume Project Description

Built an AI-powered legal contract risk analyzer using Python, Streamlit, Scikit-learn, TF-IDF vectorization, and rule-based NLP to classify legal clauses, detect risky contract patterns, generate explainable risk scores, compare contracts, and export downloadable PDF reports.

---

# Future Improvements

- Transformer-based legal clause classification
- RAG-based legal retrieval system
- OCR support for scanned contracts
- Contract summarization using LLMs
- Vector database integration
- Authentication system
- Cloud deployment
- Analytics dashboard
- Legal chatbot assistant

---

# Disclaimer

This project is developed for educational and research purposes only.

The analysis generated by this system should not be considered professional legal advice.

Always consult a qualified legal professional before making legal decisions.

---

# Author

## Aditya Yadav

B.Tech Student | AI + Full Stack Development Enthusiast

GitHub:
https://github.com/Aditya00010

---

# License

This project is licensed under the MIT License.
