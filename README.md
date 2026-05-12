
# AI-Assisted Healthcare Claim Denial Intelligence System

## Overview

This project is an AI-assisted healthcare claim denial analysis system designed to analyze denied insurance claims using EDI 835 and EDI 837 datasets.

The system performs:
- Claim denial root cause analysis
- Recoverability prediction
- Historical pattern matching
- Systemic denial pattern detection
- AI similarity search
- Batch claim processing

---

# Problem Statement

Healthcare providers lose significant revenue due to insurance claim denials.

This system helps:
- Understand WHY claims were denied
- Determine whether claims are recoverable
- Find historically similar claims
- Detect payer denial patterns
- Generate AI-assisted recommendations

---

# Datasets Used

## EDI 835 (Insurance Remittance)

Contains:
- Claim payment information
- Adjustment reason codes (CARC)
- Adjustment groups
- Procedure codes
- Paid/denied status

## EDI 837 (Original Claim Submission)

Contains:
- Payer information
- Diagnosis codes
- Provider details
- Service dates
- Authorization details

---

# Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Sentence Transformers
- Cosine Similarity
- Jupyter Notebook

---

# Project Pipeline

835 + 837 Data
        ↓
Data Merge
        ↓
CARC / RARC Mapping
        ↓
Denied Claim Extraction
        ↓
Recoverability Logic
        ↓
Historical Pattern Matching
        ↓
AI Similarity Search
        ↓
Recommendation Engine
        ↓
Business Intelligence Analytics

---

# Key Features

## 1. Root Cause Analysis

Analyzes:
- CARC codes
- RARC codes
- Filing limits
- Payer behavior
- Missing authorization
- Medical necessity

---

## 2. Recoverability Prediction

Claims categorized into:
- Recoverable
- Needs Review
- Not Recoverable

---

## 3. Historical Pattern Matching

Finds:
- Similar paid claims
- Similar denied claims
- Historical denial patterns

---

## 4. AI Similarity Search

Uses embeddings and cosine similarity to:
- Compare claims
- Retrieve similar cases
- Assist denial intelligence

---

## 5. Systemic Denial Analysis

Example:
- Payer-specific denial rates
- CPT-specific denial trends
- Modifier-based denial patterns

---

# Example Output

================================================
AI CLAIM ANALYSIS
================================================

Denial Reason:
Service not medically necessary

Adjustment Group:
Contractual Obligation

Paid Similar Claims: 1

Denied Similar Claims: 4

Systemic Denial Rate: 80.0%

Recommendation:
Historically similar claims were mostly DENIED.
Recoverability appears WEAK.

================================================

---

# Main Functions

## check_recoverability()

Determines:
- Filing validity
- Recoverability category

---

## generate_claim_analysis()

Creates:
- Root cause explanation
- Evidence-based reasoning

---

## process_claims_batch()

Processes:
- Multiple claims from Excel
- Batch AI analysis

---

# Engineering Highlights

- Modular architecture
- Batch processing support
- Scalable pipeline
- Error-safe field handling
- Production-oriented design

---

# AI/ML Design

Hybrid architecture:

1. Rule-Based Reasoning
2. Embedding Similarity Search

This prevents hallucinations while maintaining AI-assisted intelligence.

---

# Future Improvements

- Streamlit dashboard
- Real-time API deployment
- LLM-based explanation generation
- Advanced clustering
- Payer-specific ML models

---

# Author

Ashutosh Shukla

B.Tech - IIIT Raichur
AI/ML Engineer
