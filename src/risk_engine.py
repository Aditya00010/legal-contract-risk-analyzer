import os
import pickle
import re

import pandas as pd
import pdfplumber


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

vectorizer_path = os.path.join(BASE_DIR, "models", "vectorizer.pkl")
model_path = os.path.join(BASE_DIR, "models", "clause_model.pkl")

with open(vectorizer_path, "rb") as vectorizer_file:
    vectorizer = pickle.load(vectorizer_file)

with open(model_path, "rb") as model_file:
    clause_model = pickle.load(model_file)


# ---------------- NORMAL CORPORATE CLAUSES ---------------- #

normal_terms = [
    "subject to verification",
    "background check",
    "company policy",
    "training program",
    "assessment",
    "offer may be revoked",
    "subject to completion",
    "as per company requirements",
    "employment subject to",
    "mandatory training",
    "performance evaluation",
]


def is_normal_clause(sentence):
    sentence = sentence.lower()
    return any(term in sentence for term in normal_terms)


# ---------------- CONTEXT DETECTION ---------------- #

conditional_terms = [
    "if",
    "subject to",
    "provided that",
    "in case of",
    "upon",
    "unless",
]

corporate_safe_context = [
    "verification",
    "background check",
    "training",
    "assessment",
    "company policy",
    "compliance",
    "regulatory",
    "mandatory",
]


def is_conditional(sentence):
    sentence = sentence.lower()
    return any(term in sentence for term in conditional_terms)


def is_corporate_safe(sentence):
    sentence = sentence.lower()
    return any(term in sentence for term in corporate_safe_context)


# ---------------- TEXT EXTRACTION ---------------- #

def extract_text(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text


def split_into_sentences(text):
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return [sentence.strip() for sentence in sentences if sentence.strip()]


# ---------------- CLAUSE KNOWLEDGE BASE ---------------- #

clause_dict = {
    "Confidentiality": ["confidential", "non disclosure"],
    "Termination": ["terminate", "termination"],
    "Liability": ["liable", "liability", "damages", "indemnify"],
    "Payment": ["payment", "fee", "salary", "compensation"],
    "Jurisdiction": ["governing law", "jurisdiction", "court"],
}

required_clauses = list(clause_dict.keys())


# ---------------- HIGH RISK TERMS ---------------- #

high_risk_terms = {
    "No Resignation Allowed": [
        "may not resign",
        "cannot resign",
        "without employer consent",
    ],
    "Salary Control by Employer": [
        "reduce salary",
        "withhold salary",
        "at its discretion",
    ],
    "Terminate Anytime": [
        "terminate at any time without notice",
        "without severance",
    ],
    "Global Non-Compete": [
        "without geographic limitation",
        "global",
        "5 years",
    ],
    "IP Outside Employment": [
        "outside employment",
        "whether related or not",
    ],
}


# ---------------- ADVANCED LEGAL PATTERNS ---------------- #

ambiguity_terms = [
    "adequate notice",
    "reasonable notice",
    "from time to time",
    "as needed",
    "as appropriate",
]

power_imbalance_terms = [
    "sole discretion",
    "at its discretion",
    "may change at any time",
    "as determined by the employer",
]

jurisdiction_risk_terms = [
    "governing law may change",
    "jurisdiction may be changed",
]


# ---------------- CLAUSE DETECTION ---------------- #

def detect_clause(sentence):
    vec = vectorizer.transform([sentence.lower()])

    prediction = clause_model.predict(vec)[0]
    confidence = max(clause_model.predict_proba(vec)[0])

    if confidence < 0.6:
        return "Other", round(confidence, 2)

    return prediction, round(confidence, 2)


# ---------------- RISK DETECTION ---------------- #

def detect_risk(sentence):
    sentence = sentence.lower()

    if is_normal_clause(sentence):
        return "Safe"

    conditional = is_conditional(sentence)
    corporate_safe = is_corporate_safe(sentence)

    for risk, keywords in high_risk_terms.items():
        for word in keywords:
            if word in sentence:
                if conditional:
                    return "Medium"

                if corporate_safe:
                    return "Safe"

                return risk

    return "Safe"


# ---------------- ADVANCED ISSUE DETECTION ---------------- #

def detect_advanced_issues(sentence):
    sentence = sentence.lower()
    issues = []

    for word in ambiguity_terms:
        if word in sentence:
            issues.append({
                "type": "Ambiguity",
                "explanation": "This clause uses vague language.",
                "impact": "Can be interpreted in favor of the stronger party.",
                "recommendation": "Define clear and measurable terms.",
            })

    for word in power_imbalance_terms:
        if word in sentence:
            issues.append({
                "type": "Power Imbalance",
                "explanation": "One party has unilateral decision power.",
                "impact": "Creates an unfair contractual relationship.",
                "recommendation": "Make this clause mutual for both parties.",
            })

    for word in jurisdiction_risk_terms:
        if word in sentence:
            issues.append({
                "type": "Jurisdiction Risk",
                "explanation": "Legal jurisdiction can be changed unilaterally.",
                "impact": "Creates legal uncertainty.",
                "recommendation": "Fix the governing law and jurisdiction clearly.",
            })

    return issues


# ---------------- CLAUSE REVIEW ENGINE ---------------- #

def get_clause_guidance(clause):
    guidance = {
        "Termination": {
            "reason": "Unilateral or unclear termination rights detected.",
            "suggestion": "Ensure mutual termination terms with a clear notice period.",
        },
        "Payment": {
            "reason": "Payment terms may be unclear or one-sided.",
            "suggestion": "Define clear payment schedule, deductions, and penalties.",
        },
        "Liability": {
            "reason": "Liability clause may shift excessive risk.",
            "suggestion": "Limit liability and make obligations fair for both parties.",
        },
        "Confidentiality": {
            "reason": "Confidentiality scope may be too broad.",
            "suggestion": "Define scope, duration, and exceptions clearly.",
        },
        "Jurisdiction": {
            "reason": "Jurisdiction may create legal disadvantage.",
            "suggestion": "Fix governing law and court jurisdiction clearly.",
        },
    }

    return guidance.get(clause, {
        "reason": "Potential issue detected.",
        "suggestion": "Review this clause carefully.",
    })


def clause_review(df):
    reviews = []

    grouped = df.groupby("clause")

    for clause, group in grouped:
        if clause == "Other":
            continue

        issue_rows = group[
            (group["risk_flag"] != "Safe") |
            (group["advanced_issues"].str.len() > 0)
        ]
        evidence = issue_rows["sentence"].head(3).tolist()
        confidence = round(group["confidence"].mean(), 2)

        if issue_rows.empty:
            risk_level = "Low"
            reason = "No major issues detected."
            suggestion = "Clause appears balanced."
        else:
            risk_level = "High"
            guidance = get_clause_guidance(clause)
            reason = guidance["reason"]
            suggestion = guidance["suggestion"]

        reviews.append({
            "Clause": clause,
            "Risk": risk_level,
            "Reason": reason,
            "Suggestion": suggestion,
            "Confidence": confidence,
            "Evidence": evidence,
            "Total Sentences": len(group),
        })

    return reviews


# ---------------- SCORING ---------------- #

def calculate_risk_score(missing_count, high_risk_count, advanced_issue_count):
    missing_penalty = missing_count * 10
    high_risk_penalty = high_risk_count * 8
    advanced_issue_penalty = advanced_issue_count * 4

    raw_score = 100 - missing_penalty - high_risk_penalty - advanced_issue_penalty
    final_score = max(0, min(100, raw_score))

    return final_score, {
        "Starting Score": 100,
        "Missing Clause Penalty": missing_penalty,
        "High Risk Clause Penalty": high_risk_penalty,
        "Advanced Issue Penalty": advanced_issue_penalty,
        "Final Score": final_score,
    }


# ---------------- MAIN CONTRACT ANALYSIS ---------------- #

def analyze_contract(file):
    text = extract_text(file)
    sentences = split_into_sentences(text)

    df = pd.DataFrame(sentences, columns=["sentence"])

    clause_results = df["sentence"].apply(detect_clause)
    df["clause"] = clause_results.apply(lambda result: result[0])
    df["confidence"] = clause_results.apply(lambda result: result[1])
    df["risk_flag"] = df["sentence"].apply(detect_risk)
    df["advanced_issues"] = df["sentence"].apply(detect_advanced_issues)

    detected_clauses = df["clause"].unique()

    missing_clauses = [
        clause for clause in required_clauses
        if clause not in detected_clauses
    ]

    high_risk_df = df[df["risk_flag"] != "Safe"]
    high_risk_count = len(high_risk_df)

    advanced_issues_df = df[df["advanced_issues"].str.len() > 0]
    advanced_issue_count = len(advanced_issues_df)

    risk_score, score_breakdown = calculate_risk_score(
        len(missing_clauses),
        high_risk_count,
        advanced_issue_count,
    )

    reviews = clause_review(df)

    return {
        "text": text,
        "sentences": df,
        "risk_score": risk_score,
        "score_breakdown": score_breakdown,
        "missing_clauses": missing_clauses,
        "detected_clauses": detected_clauses,
        "high_risk_df": high_risk_df,
        "high_risk_count": high_risk_count,
        "advanced_issues_df": advanced_issues_df,
        "advanced_issue_count": advanced_issue_count,
        "clause_reviews": reviews,
    }
