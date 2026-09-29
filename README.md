# InfraGuard AI

InfraGuard AI is an AI-powered Infrastructure-as-Code (IaC) security analysis platform.

It is designed to scan infrastructure configuration files, identify security and configuration issues, and provide AI-assisted explanations and remediation recommendations.

---

## Project Objectives

- Scan Infrastructure-as-Code files.
- Identify security and configuration vulnerabilities.
- Integrate multiple security scanners.
- Normalize scanner results into a common format.
- Use AI to explain security findings.
- Provide remediation recommendations.
- Display findings through a web dashboard.
- Generate an overall infrastructure readiness assessment.

---

## Technology Stack

### Backend
- Python
- FastAPI
- Uvicorn

### Security Scanners
- Checkov
- Trivy
- TFLint
- Hadolint
- kube-linter

### Frontend
- React
- JavaScript

### AI
- AI/LLM-based analysis

### DevOps
- Git
- GitHub
- Docker
- Docker Compose

---

## Project Structure

```text
Infraguard/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── api/
│   ├── scanners/
│   ├── ai/
│   ├── models/
│   └── services/
│
├── frontend/
│
├── sample_iac/
│   ├── terraform/
│   ├── docker/
│   └── kubernetes/
│
├── reports/
├── tests/
├── devops/
├── docs/
│
├── .gitignore
├── .env.example
└── README.md