# 🚀 SmartMail AI Agent

<p align="center">
  <strong>Intelligent Multi-Agent Email Automation System</strong>
</p>

<p align="center">
  Automate email classification, meeting coordination, and software bug triage using specialized agents.
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Integration-181717?logo=github&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

</p>

---

## Table of Contents

- [1. Introduction](#1-introduction)
- [2. Project Objectives](#2-project-objectives)
- [3. System Architecture](#3-system-architecture)
- [4. How SmartMail Works](#4-how-smartmail-works)
- [5. Multi-Agent System](#5-multi-agent-system)
- [6. Technology Stack](#6-technology-stack)
- [7. Project Structure](#7-project-structure)
- [8. Installation and Setup](#8-installation-and-setup)
- [9. Testing and Current Results](#9-testing-and-current-results)
- [10. Security](#10-security)
- [11. Development Roadmap](#11-development-roadmap)
- [12. Terms of Use, Privacy & Disclaimer](#12-terms-of-use-privacy--disclaimer)

---

## 1. Introduction

**SmartMail AI Agent** is a modular multi-agent email automation platform designed to reduce manual inbox triage and connect email workflows with developer and productivity tools.

A central orchestrator coordinates specialized agents to classify incoming messages, assess priority, extract meeting details, and detect software bug reports. The roadmap targets integrations with **Gmail**, **Google Calendar**, and **GitHub**.

## 2. Project Objectives

- Classify and categorize incoming emails automatically.
- Assign priority levels (`Critical`, `High`, `Medium`, `Low`).
- Detect meeting requests and extract scheduling metadata.
- Identify software bugs and customer feedback for GitHub issue preparation.
- Integrate with Gmail, Google Calendar, and GitHub APIs (in progress).
- Provide a centralized web dashboard for reviewing agent outputs (planned).

---

## 3. System Architecture

SmartMail separates responsibilities across specialized agents coordinated by a central orchestrator.

```mermaid
flowchart TD
    A["📩 Incoming Emails"] --> B["Email Classification Agent"]
    B --> C["Main Orchestrator"]

    C --> D["Meeting Scheduling Agent"]
    C --> E["Bug Feedback Agent"]
    C --> F["Priority and Action Analysis"]

    D --> G["Meeting Information"]
    G --> H["Google Calendar Integration<br/>(Planned)"]

    E --> I["Bug Details and Severity"]
    I --> J["GitHub Integration Agent<br/>(Planned)"]
    J --> K["GitHub Issues<br/>(Planned)"]

    F --> L["Email Processing Results"]

    G --> L
    I --> L

    L --> M["Web Dashboard<br/>(Planned)"]

    style C fill:#dbeafe,stroke:#2563eb,color:#111827
    style M fill:#dcfce7,stroke:#16a34a,color:#111827
```

| Component | Responsibility | Status |
|---|---|---|
| Email Classification Agent | Categorizes emails and determines priority | Active |
| Meeting Scheduling Agent | Extracts meeting dates, times, titles, and duration | Active |
| Bug Feedback Agent | Detects bugs, severity, and affected components | Active |
| Main Orchestrator | Routes payloads, merges outputs, and handles errors | Active |
| GitHub Integration Agent | Creates and manages GitHub issues from bug reports | Planned |
| Web Dashboard | Displays processing results and audit history | Planned |

---

## 4. How SmartMail Works

```mermaid
flowchart TD
    A["Receive Incoming Email"] --> B["Email Classification"]
    B --> C{"Identify Email Type"}

    C -->|"Meeting Request"| D["Meeting Scheduling Agent"]
    C -->|"Bug Report"| E["Bug Feedback Agent"]
    C -->|"Other Email"| F["General Email Processing"]

    D --> G["Extract Date, Time and Duration"]
    E --> H["Extract Bug Description and Severity"]
    H --> I["Prepare GitHub Issue"]

    G --> J["Main Orchestrator"]
    I --> J
    F --> J

    J --> K["Generate Structured Results"]
    K --> L["Return Processing Response"]
```

1. Ingest the incoming email payload.
2. Classify category and priority.
3. Dispatch to relevant specialized agents (`Meeting Scheduling`, `Bug Feedback`, or general processing).
4. Aggregate structured results via the orchestrator.
5. Return the API response.

---

## 5. Multi-Agent System

### 5.1 Email Classification Agent

- **Categories:** `Technical Issue`, `Meeting Request`, `Billing`, `Sales`, `Support`, `General`
- **Priority levels:**

| Priority | Typical Scope |
|---|---|
| Critical | Production outages and severe incidents |
| High | Time-sensitive requests and deadlines |
| Medium | Standard operational communication |
| Low | Newsletters and promotional messages |

- **Outputs:** Category, priority, action flags, suggested next steps, and rationale.

### 5.2 Meeting Scheduling Agent

Detects scheduling intent and normalizes meeting metadata.

```json
{
  "is_meeting_request": true,
  "requires_scheduling": true,
  "meeting_date": "2026-12-26",
  "meeting_time": "3:00PM",
  "duration_minutes": 30,
  "meeting_title": "Project Discussion Meeting",
  "status": "ready_for_availability_check"
}
```

Calendar availability checks and automatic event creation are planned.

### 5.3 Bug Feedback Agent

Extracts technical defects and prepares issue payloads (`Critical`, `High`, `Medium`, `Low`).

```json
{
  "bug_detected": true,
  "bug_title": "URGENT: Production server is down",
  "severity": "critical",
  "affected_component": "Server / Infrastructure",
  "github_issue_ready": true,
  "github_issue_status": "pending_creation"
}
```

### 5.4 GitHub Integration Agent (Planned)

Will map detected bugs to target repositories with automated titles, bodies, severity labels, and issue URL tracking.

### 5.5 Main Orchestrator

Coordinates agent execution, aggregates responses, and isolates per-agent failures.

---

## 6. Technology Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,fastapi,git,github,vscode" alt="SmartMail technology stack" />
</p>

| Layer | Technologies |
|---|---|
| Backend & Validation | Python 3.10+, FastAPI, Pydantic |
| Extraction & Tooling | Regular Expressions, Git, GitHub |
| Planned Integrations | Gmail API, Google Calendar API, GitHub API, OpenAI API, Web UI |

---

## 7. Project Structure

```text
SmartMail-AI-Agent/
├── app/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── email_agent.py
│   │   ├── meeting_agent.py
│   │   ├── bug_agent.py
│   │   ├── github_agent.py
│   │   └── orchestrator.py
│   ├── data/
│   │   └── sample_emails.py
│   ├── integrations/
│   ├── models/
│   │   └── email_models.py
│   └── main.py
├── test_bug.py
├── test_meeting.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

> Note: `github_agent.py` and several integration modules are evolving as development progresses.

---

## 8. Installation and Setup

### Prerequisites

- Python 3.10+
- Git
- A GitHub account (for planned issue integrations)

### Setup Steps

```bash
git clone [https://github.com/Dhanush782006/SmartMail-AI-Agent.git](https://github.com/Dhanush782006/SmartMail-AI-Agent.git)
cd SmartMail-AI-Agent
python -m venv venv
```

Activate the virtual environment (Windows PowerShell):

```powershell
venv\Scripts\Activate.ps1
```

Install dependencies and configure environment variables:

```bash
pip install -r requirements.txt
cp .env.example .env
```

```env
OPENAI_API_KEY=your_openai_api_key
GITHUB_TOKEN=your_github_token
GITHUB_REPOSITORY=Dhanush782006/SmartMail-AI-Agent
```

Run the API server:

```bash
python -m uvicorn app.main:app --reload
```

- Local API: `http://127.0.0.1:8000`
- Interactive docs: `http://127.0.0.1:8000/docs`

---

## 9. Testing and Current Results

```bash
python test_meeting.py
python test_bug.py
```

Sample 5-email dataset run:

| Metric | Value |
|---|---:|
| Total Emails | 5 |
| Successful | 5 |
| Failed | 0 |
| Meeting Requests Detected | 1 |
| Critical Bug Reports Detected | 1 |

*Sample fixture results only; not a production SLA or accuracy benchmark.*

---

## 10. Security

- Keep secrets in `.env` and never commit credentials or personal access tokens.
- Apply least-privilege scopes for OAuth and API tokens.
- Validate payloads with Pydantic before routing to downstream agents.
- Redact sensitive email bodies and PII in application logs.

---

## 11. Development Roadmap

| Phase | Milestone | Status |
|---|---|---|
| 1–5 | Backend API, Email/Meeting/Bug Agents, Orchestrator | Completed |
| 6 | GitHub API Integration | Planned |
| 7 | Gmail Integration | Planned |
| 8 | Google Calendar Integration | Planned |
| 9 | Web Dashboard | Planned |
| 10 | OpenAI API Integration | Planned |
| 11 | End-to-End Testing & Deployment | Planned |

---

## 12. Terms of Use, Privacy & Disclaimer

- **Acceptable Use:** Use this project only on accounts, mailboxes, calendars, and repositories you own or are explicitly authorized to automate. Do not use it for spam, unauthorized scraping, credential harvesting, or abusive API traffic.
- **Third-Party Terms:** Integrations with Gmail, Google Calendar, GitHub, and OpenAI (when enabled) are governed by each provider's Terms of Service, API policies, and rate limits.
- **Data Privacy & Compliance:** Incoming emails can contain confidential data, credentials, or PII. Before connecting live mailboxes or LLM APIs, review data-retention settings, obtain necessary consent, and verify compliance with applicable laws (such as GDPR or DPDP).
- **No Warranty / AI Limitations:** Provided **"as is"** without warranties of any kind. Classification, scheduling extraction, and bug severity outputs can be wrong—require human review before sending replies, booking external meetings, or opening public issues.
- **License:** Add a `LICENSE` file to the repository (for example, MIT or Apache-2.0) and reference it here so reuse terms are legally unambiguous.
