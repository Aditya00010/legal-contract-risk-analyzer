# AI Legal Contract Risk Analyzer

An AI-powered Streamlit application that analyzes legal contract PDFs, detects risky clauses, identifies missing contract terms, and generates an explainable risk report.

This project combines machine learning, NLP, and rule-based legal reasoning to make contract review easier to understand for non-legal users.

## Problem Statement

Legal contracts can be difficult to understand, especially for students, employees, freelancers, and small business owners. Important risks are often hidden inside clauses related to termination, payment, liability, confidentiality, and jurisdiction.

This project helps users quickly screen a contract before taking a deeper legal review.

## Key Features

- Upload and analyze one or more contract PDFs
- Extract text from PDF documents using `pdfplumber`
- Classify legal clauses using TF-IDF and a machine learning model
- Detect high-risk legal patterns with a rule-based risk engine
- Show exact contract sentences that caused risk flags
- Display model confidence for detected clauses
- Calculate an explainable risk score out of 100
- Compare multiple contracts side by side
- Generate downloadable PDF risk reports
- Generate a local legal-style summary from detected risks

## Tech Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- TF-IDF Vectorization
- Logistic Regression / ML clause classifier
- pdfplumber
- FPDF

## How It Works

1. The user uploads a contract PDF.
2. The app extracts text from the PDF.
3. The text is split into sentences.
4. A trained ML model classifies each sentence into a clause type.
5. The rule-based risk engine checks for risky patterns and advanced issues.
6. The app calculates a risk score based on:
   - Missing required clauses
   - High-risk clause patterns
   - Ambiguous or one-sided legal language
7. Results are shown in a dashboard with clause-level evidence.
8. A PDF report can be downloaded.

## Project Structure

```text
legal-contract-risk-analyzer/
├── app/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── models/
│   ├── clause_model.pkl
│   └── vectorizer.pkl
├── notebooks/
├── reports/
├── src/
│   └── risk_engine.py
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/legal-contract-risk-analyzer.git
cd legal-contract-risk-analyzer
pip install -r requirements.txt
```

For a lighter app-only setup, especially for deployment:

```bash
pip install -r requirements-app.txt
```

## Run the Application

```bash
python -m streamlit run app/app.py
```

## Risk Score Logic

The score starts at 100 and applies penalties:

- Missing required clause: `-10`
- High-risk sentence pattern: `-8`
- Advanced issue such as ambiguity or power imbalance: `-4`

The final score is clamped between 0 and 100.

## Use Cases

- Employment contract review
- Offer letter screening
- NDA review
- Vendor agreement comparison
- Educational legal-tech demonstration

## Resume Highlight

Built an AI-powered legal contract risk analyzer using Python, Streamlit, Scikit-learn, TF-IDF, and rule-based NLP to classify legal clauses, detect high-risk terms, compare contracts, generate explainable risk summaries, and export PDF reports.

## Future Improvements

- Add a larger domain-specific legal dataset
- Improve clause classification with transformer-based models
- Add OCR support for scanned PDFs
- Add charts for clause distribution and risk categories
- Deploy the app on Streamlit Community Cloud
- Add unit tests for the risk engine

## Disclaimer

This project is for educational contract risk screening only. It does not provide legal advice and should not replace review by a qualified legal professional.

## Author

Aditya Yadav
