# Vendor Risk Analyzer 🔍

An AI-powered vendor risk assessment tool that analyzes third-party vendors 
and generates structured risk reports — built to explore how AI can automate 
third-party risk management workflows.

## Why I Built This

Third-party risk management is a critical but manual process in most 
organizations. This tool explores how LLMs can automate vendor risk 
assessment by analyzing unstructured vendor information and generating 
structured, actionable risk reports instantly.

## What It Does

- Takes vendor details as input (company name, industry, size, services)
- Analyzes risk across 4 dimensions: Financial, Compliance, Operational, Cybersecurity
- Generates an overall risk score (1-10)
- Provides specific risk flags and actionable recommendations
- Saves reports to file for documentation

## Sample Output
VENDOR RISK ASSESSMENT REPORT

FINANCIAL RISK: Medium
Reasoning: Company is relatively small with 200 employees...

COMPLIANCE RISK: Medium
Reasoning: ISO 27001 certification claimed but unverified...

OPERATIONAL RISK: Low
Reasoning: 6 years in operation suggests stable processes...

CYBERSECURITY RISK: High
Reasoning: Unverified certifications and access to finance data...

OVERALL RISK SCORE: 6/10
KEY RISK FLAGS:

Unverified ISO 27001 certification
Access to sensitive financial data
Small company size increases vendor dependency risk


RECOMMENDATION: Approve with Conditions
Action Items:

Request ISO 27001 certificate verification
Conduct security audit before contract signing
Add data breach liability clause to contract




## Tech Stack

- Python 3.13
- Groq API (LLaMA 3.3 70B)
- python-dotenv

## Setup

1. Clone the repository
2. Install dependencies:
```bash
   pip install groq python-dotenv
```
3. Create a `.env` file:
GROQ_API_KEY=your_groq_api_key
4. Run:
```bash
   python app.py
```

## Future Improvements

- Web interface for easier input
- Batch processing multiple vendors simultaneously
- Integration with company databases for automated data pull
- Risk trend tracking over time
- PDF report generation