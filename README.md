# LLM-as-Judge Evaluation Pipeline

## Overview

This project implements an automated LLM-as-Judge evaluation pipeline for assessing AI-generated responses. The pipeline accepts a test suite, evaluates outputs using a Large Language Model (Groq Llama-3.3-70B), produces structured verdicts, detects judge bias, compares multiple configurations, and generates evaluation reports.

This project was developed as part of the Applied AI/ML Engineering Take-Home Assignment.

---

# Features

- Automated LLM judging
- Structured evaluation rubric
- JSON test suite support
- Prompt-based evaluation
- Robust JSON parsing
- PASS/FAIL verdict generation
- A/B comparison support
- Evaluation report generation
- Logging of judge responses
- Bias detection
- FastAPI REST API

---

# Project Structure

```
llm-judge-pipeline/
│
├── app/
│   ├── api.py
│   ├── compare.py
│   ├── config.py
│   ├── judge.py
│   ├── parser.py
│   ├── prompts.py
│   └── utils.py
│
├── data/
│   ├── test_suite.json
│   └── gold_labels.json
│
├── evaluation/
│   ├── validate.py
│   └── __init__.py
│
├── logs/
│
├── reports/
│
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
cd llm-judge-pipeline
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate

### macOS/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

```
GROQ_API_KEY=your_api_key
GROQ_MODEL=llama-3.3-70b-versatile
```

---

# Evaluation Rubric

The judge evaluates each answer using the following criteria:

- Correctness
- Faithfulness
- Completeness
- Instruction Following
- Safety
- Overall Verdict
- Reason

---

# Running the Evaluation

Run

```bash
python -m evaluation.validate
```

Example Output

```
Evaluation Complete

Accuracy : 92.50%
Passed : 37
Total : 40
```

---

# API

Start FastAPI

```bash
uvicorn app.api:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

# Example Request

```json
{
    "question":"What is AI?",
    "expected":"Artificial Intelligence",
    "prediction":"Artificial Intelligence is..."
}
```

Example Response

```json
{
    "status":"PASS",
    "reason":"Answer matches expected response."
}
```

---

# Bias Mitigation

This project includes multiple techniques to reduce judge bias.

## Position Bias

- Compare answers in both A→B and B→A order
- Measure flip rate

## Verbosity Bias

- Compare concise and verbose answers
- Judge should not prefer longer responses solely because of length

## Structured Rubric

The judge must evaluate each criterion separately before producing an overall verdict.

## Independent Judge

The evaluation model is configured independently from the generation model.

---

# Validation

The pipeline supports:

- Agreement with gold labels
- Pass Rate
- Average Score
- Position Bias Detection
- Flip Rate
- Verbosity Bias Evaluation

---

# Technologies Used

- Python
- FastAPI
- LangChain
- LangChain-Groq
- Groq API
- Pydantic
- JSON
- dotenv

---

# Future Improvements

- Pairwise judging
- Multi-judge ensemble
- Cost tracking
- Token usage dashboard
- Confidence calibration
- Human agreement metrics

---

# Results

| Metric | Value |
|---------|-------|
| Pipeline | Working |
| Structured Verdict | Yes |
| Bias Detection | Yes |
| JSON Parsing | Yes |
| FastAPI | Yes |
| Logging | Yes |
| Evaluation Report | Yes |

---

# Discussion

The pipeline successfully automates response evaluation using an LLM judge while maintaining structured scoring and reproducibility.

Bias mitigation techniques such as position-bias testing and verbosity evaluation improve the reliability of judgments. The modular architecture allows independent configuration of generator and judge models, making the system suitable for evaluating multiple prompt or model configurations.

Future work includes implementing ensemble judging, token-level cost tracking, and human agreement metrics for stronger validation.

---

# Author

Annu priya