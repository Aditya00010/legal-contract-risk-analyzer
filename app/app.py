import os
import random
import sys

import pandas as pd
import streamlit as st
from fpdf import FPDF


# ---------------- PROJECT SETUP ---------------- #

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

sys.path.append(PROJECT_ROOT)
from src.risk_engine import analyze_contract


# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Legal Contract Risk Analyzer",
    layout="wide",
)

st.markdown("""
<style>
    .main-header {
        padding: 1rem 0 0.5rem 0;
    }
    .subtitle {
        color: #475569;
        font-size: 1rem;
        margin-bottom: 1rem;
    }
    .risk-box {
        border: 1px solid #dbe3ef;
        border-radius: 8px;
        padding: 18px;
        background: #ffffff;
    }
    .risk-label {
        color: #475569;
        font-size: 0.9rem;
        margin-bottom: 4px;
    }
    .risk-score {
        color: #0f172a;
        font-size: 2.4rem;
        font-weight: 700;
        line-height: 1;
    }
    .small-note {
        color: #64748b;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- HELPER FUNCTIONS ---------------- #

def get_risk_level(score):
    if score >= 80:
        return "Low Risk", "success"
    if score >= 50:
        return "Medium Risk", "warning"
    return "High Risk", "error"


def show_status(message, status_type):
    if status_type == "success":
        st.success(message)
    elif status_type == "warning":
        st.warning(message)
    else:
        st.error(message)


def generate_clause_aware_explanation(result, contract_name):
    risk_score = result["risk_score"]
    missing = result["missing_clauses"]
    reviews = result["clause_reviews"]

    if risk_score < 50:
        intro = random.choice([
            "This contract raises serious legal concerns.",
            "From a legal standpoint, this agreement is high-risk.",
            "This agreement contains multiple risk-heavy provisions.",
        ])
    elif risk_score < 75:
        intro = random.choice([
            "This contract presents a moderate level of legal risk.",
            "Overall, the agreement has some concerning elements.",
            "The contract appears acceptable but includes notable risks.",
        ])
    else:
        intro = random.choice([
            "This contract appears relatively balanced.",
            "Overall, the agreement is fairly low-risk.",
            "The contract structure is generally safe with minor concerns.",
        ])

    clause_issues = [
        f"{review['Clause']}: {review['Reason']}"
        for review in reviews
        if review["Risk"] == "High"
    ]

    if clause_issues:
        clause_text = "Key concerns include:\n- " + "\n- ".join(clause_issues)
    else:
        clause_text = "No major clause-level risks were detected."

    if missing:
        missing_text = f"The contract is missing important clauses: {', '.join(missing)}."
    else:
        missing_text = "The contract includes the main clauses checked by this system."

    return f"""
{intro}

{clause_text}

{missing_text}

This tool is an educational risk-screening assistant. A qualified legal review is still recommended before signing.
"""


def create_pdf_report(text):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    safe_text = text.encode("latin-1", "replace").decode("latin-1")

    for line in safe_text.split("\n"):
        pdf.multi_cell(0, 8, line)

    return pdf.output(dest="S").encode("latin-1")


def build_report_text(contract_name, result, explanation=""):
    lines = [
        "AI LEGAL CONTRACT RISK REPORT",
        "",
        f"Contract: {contract_name}",
        f"Risk Score: {result['risk_score']}/100",
        f"Missing Clauses: {', '.join(result['missing_clauses']) or 'None'}",
        f"High Risk Items: {result['high_risk_count']}",
        f"Advanced Issues: {result['advanced_issue_count']}",
        "",
        "Score Breakdown:",
    ]

    for label, value in result["score_breakdown"].items():
        lines.append(f"- {label}: {value}")

    lines.extend(["", "Clause Review:"])

    for review in result["clause_reviews"]:
        lines.append(f"- {review['Clause']} ({review['Risk']}): {review['Reason']}")

    if explanation:
        lines.extend(["", "AI Summary:", explanation])

    return "\n".join(lines)


def show_single_contract(file, result, summary_mode):
    score = result["risk_score"]
    risk_label, status_type = get_risk_level(score)

    left, right = st.columns([1, 2])

    with left:
        st.markdown(f"""
        <div class="risk-box">
            <div class="risk-label">Risk Score</div>
            <div class="risk-score">{score}/100</div>
            <div class="small-note">{risk_label}</div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.subheader(file.name)
        show_status(risk_label, status_type)
        st.progress(score)
        st.caption("Higher score means safer contract based on detected clauses and risk patterns.")

    metric1, metric2, metric3, metric4 = st.columns(4)
    metric1.metric("Missing Clauses", len(result["missing_clauses"]))
    metric2.metric("High Risk Items", result["high_risk_count"])
    metric3.metric("Advanced Issues", result["advanced_issue_count"])
    metric4.metric("Detected Clauses", len(result["detected_clauses"]))

    st.divider()

    tab_summary, tab_clauses, tab_evidence, tab_report = st.tabs([
        "Summary",
        "Clause Analysis",
        "Risk Evidence",
        "Report",
    ])

    explanation = ""

    with tab_summary:
        if result["missing_clauses"]:
            st.warning("Missing clauses: " + ", ".join(result["missing_clauses"]))
        else:
            st.success("No required clauses are missing.")

        st.subheader("Score Breakdown")
        breakdown_df = pd.DataFrame(
            result["score_breakdown"].items(),
            columns=["Factor", "Value"],
        )
        st.dataframe(breakdown_df, width="stretch", hide_index=True)

        st.info("Disclaimer: This project is for educational contract risk screening and is not legal advice.")

        if summary_mode:
            st.subheader("AI Assistance")
            explanation = generate_clause_aware_explanation(result, file.name)
            st.write(explanation)

    with tab_clauses:
        selected_risk = st.radio(
            "Filter clauses",
            ["All", "High", "Low"],
            horizontal=True,
        )

        reviews = result["clause_reviews"]
        if selected_risk != "All":
            reviews = [review for review in reviews if review["Risk"] == selected_risk]

        if not reviews:
            st.info("No clauses found for this filter.")

        for review in reviews:
            with st.expander(f"{review['Clause']} - {review['Risk']}"):
                st.write(f"**Model confidence:** {int(review['Confidence'] * 100)}%")
                st.write(f"**Reason:** {review['Reason']}")
                st.write(f"**Suggestion:** {review['Suggestion']}")
                st.write(f"**Sentences checked:** {review['Total Sentences']}")

                if review["Evidence"]:
                    st.write("**Evidence from contract:**")
                    for sentence in review["Evidence"]:
                        st.markdown(f"> {sentence}")

    with tab_evidence:
        high_risk_df = result["high_risk_df"]

        if high_risk_df.empty:
            st.success("No high-risk sentence patterns were found.")
        else:
            display_df = high_risk_df[[
                "clause",
                "risk_flag",
                "confidence",
                "sentence",
            ]].rename(columns={
                "clause": "Clause",
                "risk_flag": "Risk Pattern",
                "confidence": "Confidence",
                "sentence": "Sentence",
            })
            st.dataframe(display_df, width="stretch", hide_index=True)

        advanced_df = result["advanced_issues_df"]

        if not advanced_df.empty:
            st.subheader("Advanced Issues")
            for _, row in advanced_df.iterrows():
                with st.expander(row["sentence"][:120]):
                    for issue in row["advanced_issues"]:
                        st.write(f"**Type:** {issue['type']}")
                        st.write(f"**Impact:** {issue['impact']}")
                        st.write(f"**Recommendation:** {issue['recommendation']}")

    with tab_report:
        report_text = build_report_text(file.name, result, explanation)
        st.text_area("Report Preview", report_text, height=360)
        pdf = create_pdf_report(report_text)
        st.download_button(
            "Download PDF Report",
            pdf,
            file_name=f"{os.path.splitext(file.name)[0]}_risk_report.pdf",
        )


def show_multi_contract_results(uploaded_files, summary_mode):
    rows = []
    reports = []

    for file in uploaded_files:
        result = analyze_contract(file)
        explanation = ""
        if summary_mode:
            explanation = generate_clause_aware_explanation(result, file.name)
        risk_label, _ = get_risk_level(result["risk_score"])

        rows.append({
            "Contract": file.name,
            "Score": result["risk_score"],
            "Risk Level": risk_label,
            "Missing Clauses": len(result["missing_clauses"]),
            "High Risk Items": result["high_risk_count"],
            "Advanced Issues": result["advanced_issue_count"],
        })
        reports.append(build_report_text(file.name, result, explanation))

    df = pd.DataFrame(rows).sort_values(by="Score", ascending=False)

    st.subheader("Contract Comparison")
    st.dataframe(df, width="stretch", hide_index=True)

    best_contract = df.iloc[0]["Contract"]
    riskiest_contract = df.iloc[-1]["Contract"]

    col1, col2 = st.columns(2)
    col1.success(f"Safest contract: {best_contract}")
    col2.error(f"Needs most review: {riskiest_contract}")

    combined_report = "\n\n" + ("-" * 60) + "\n\n"
    combined_report = combined_report.join(reports)

    pdf = create_pdf_report(combined_report)
    st.download_button(
        "Download Comparison Report",
        pdf,
        file_name="contract_comparison_report.pdf",
    )


# ---------------- APP UI ---------------- #

st.markdown("""
<div class="main-header">
    <h1>AI Legal Contract Risk Analyzer</h1>
    <div class="subtitle">
        Upload contract PDFs to detect risky clauses, missing terms, and explainable legal issues.
    </div>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("Settings")
    summary_mode = st.toggle("Enable AI Assistance", value=False)
    st.caption("Summary is generated locally from detected clauses and risk score.")
    st.divider()
    st.caption("Educational tool only. Not a substitute for legal advice.")

uploaded_files = st.file_uploader(
    "Upload contract PDF files",
    type="pdf",
    accept_multiple_files=True,
)

if not uploaded_files:
    st.info("Upload one or more PDF contracts to begin analysis.")
elif len(uploaded_files) == 1:
    selected_file = uploaded_files[0]
    analysis_result = analyze_contract(selected_file)
    show_single_contract(selected_file, analysis_result, summary_mode)
else:
    show_multi_contract_results(uploaded_files, summary_mode)
