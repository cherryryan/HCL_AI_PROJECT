# Travel Reimbursement Approval Agent

## Overview

This project is a lightweight **Agentic AI** application built using **FastAPI** and **CrewAI**.

The application evaluates employee travel reimbursement claims based on the company's travel reimbursement policy.

Instead of hardcoding all business decisions, a CrewAI Agent uses multiple tools to analyze claims and produce a structured reimbursement decision.

The final output follows the assignment specification and returns one of the following decisions:

- APPROVE
- PARTIAL_APPROVE
- REJECT
- MANUAL_REVIEW

---

# Technologies Used

- Python 3.10+
- FastAPI
- CrewAI
- OpenAI / Azure OpenAI / Ollama
- Pydantic
- Pandas
- Matplotlib

---

# Project Structure

```
travel_reimbursement_agent/

│
├── app/
│
├── data/
│ ├── policy.py
│ └── sample_claims.py
│
├── prompts/
│ └── decision_prompt.py
│
├── services/
│ └── travel_service.py
│
├── tools/
│ ├── policy_lookup.py
│ ├── receipt_checker.py
│ ├── limit_checker.py
│ ├── approval_checker.py
│ └── output_validator.py
│
├── agents.py
├── crew.py
├── tasks.py
├── models.py
├── config.py
├── main.py
│
├── test_tools.py
├── requirements.txt
├── .env
└── README.md
```

---

# Folder Explanation

## app/

Contains the complete application source code.

---

## data/

Contains static data required by the application.

### policy.py

Contains the Travel Reimbursement Policy used by the AI Agent.

### sample_claims.py

Contains the five sample claims provided in the assignment.

---

## prompts/

Contains prompt templates given to the LLM.

Keeping prompts separate makes them easy to maintain and improve.

---

## services/

Contains business services.

Example:

TravelService

Responsible for communicating between FastAPI and CrewAI.

---

## tools/

Contains CrewAI custom tools.

Each tool performs one responsibility.

### PolicyLookupTool

Returns applicable policy rules.

### ReceiptCheckerTool

Checks whether mandatory receipts are