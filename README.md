# 🚀 SmartMail AI Agent

<p align="center">
  <strong>Intelligent Multi-Agent Email Automation System</strong>
</p>

<p align="center">
  Automate email management, meeting coordination, and software bug tracking with specialized agents.
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Integration-181717?logo=github&logoColor=white)
![Status](https://img.shields.io/badge/Project-In%20Development-orange)

</p>

---

## 📌 1. Introduction

SmartMail AI Agent is an intelligent multi-agent email automation platform designed to simplify email management and automate repetitive business workflows.

The system uses specialized agents coordinated through a central orchestrator to analyze incoming emails, identify priorities, extract meeting information, and detect software bug reports.

The long-term vision is to connect email communication with services such as Gmail, Google Calendar, and GitHub.

## 🎯 2. Project Objectives

- Automatically classify and categorize incoming emails.
- Identify critical, high, medium, and low-priority messages.
- Detect meeting requests and extract scheduling information.
- Identify software bugs and customer feedback.
- Prepare GitHub issues from detected bug reports.
- Integrate Gmail for email processing.
- Integrate Google Calendar for meeting scheduling.
- Provide a centralized web dashboard.
- Reduce manual email-management effort.

---
## 🏗️ 3. System Architecture

SmartMail AI Agent follows a modular multi-agent architecture. Incoming emails are processed through FastAPI and coordinated by a central orchestrator, which delegates tasks to specialized agents for email classification, meeting extraction, and bug detection.

### Overall System Architecture

```mermaid
flowchart TD

    A["CLIENT / USER"]
    A -->|"Incoming Emails"| B

    subgraph API["FASTAPI - API LAYER"]
        B["Email API"]
        B1["Validate Email Data"]
        B2["Prepare Email Record"]
        B3["Send Email for Processing"]

        B --> B1
        B1 --> B2
        B2 --> B3
    end

    B3 --> C

    subgraph ORCHESTRATOR["MAIN ORCHESTRATOR"]
        C["Receive Email"]
        C1["Invoke Email Classification Agent"]
        C2["Analyze Classification Result"]

        C --> C1
        C1 --> C2
    end

    subgraph AGENTS["SPECIALIZED AGENT PROCESSING"]

        subgraph EMAIL["EMAIL CLASSIFICATION AGENT"]
            D1["Identify Email Category"]
            D2["Determine Priority"]
            D3["Identify Required Action"]

            D1 --> D2
            D2 --> D3
        end

        subgraph MEETING["MEETING SCHEDULING AGENT"]
            E1["Detect Meeting Request"]
            E2["Extract Meeting Date"]
            E3["Extract Meeting Time"]
            E4["Extract Duration"]
            E5["Generate Meeting Details"]

            E1 --> E2
            E2 --> E3
            E3 --> E4
            E4 --> E5
        end

        subgraph BUG["BUG FEEDBACK AGENT"]
            F1["Detect Bug Report"]
            F2["Extract Bug Description"]
            F3["Identify Bug Severity"]
            F4["Identify Affected Component"]
            F5["Prepare GitHub Issue"]

            F1 --> F2
            F2 --> F3
            F3 --> F4
            F4 --> F5
        end

    end

    C1 --> D1
    C2 -->|"Meeting Request"| E1
    C2 -->|"Bug Report"| F1
    C2 -->|"Other Email"| G["General Email Processing"]

    E5 --> H["GOOGLE CALENDAR INTEGRATION<br/>PLANNED"]
    F5 --> I["GITHUB API INTEGRATION<br/>PLANNED"]

    subgraph RESULT["RESULT PROCESSING"]
        J["Combine Agent Results"]
        J1["Generate Structured Response"]
        J2["Update Processing Status"]
        J3["Handle Processing Errors"]

        J --> J1
        J1 --> J2
        J2 --> J3
    end

    D3 --> J
    E5 --> J
    F5 --> J
    G --> J

    H -.-> J
    I -.-> J

    J3 --> K["CLIENT RESPONSE"]

    K --> L["Processed Email Details"]
    K --> M["Meeting Information"]
    K --> N["Bug Detection Results"]

    L --> O["WEB DASHBOARD - PLANNED"]
    M --> O
    N --> O

    style API fill:#dbeafe,stroke:#2563eb,color:#111827
    style ORCHESTRATOR fill:#ede9fe,stroke:#7c3aed,color:#111827
    style EMAIL fill:#dcfce7,stroke:#16a34a,color:#111827
    style MEETING fill:#fef3c7,stroke:#d97706,color:#111827
    style BUG fill:#fee2e2,stroke:#dc2626,color:#111827
    style RESULT fill:#e0f2fe,stroke:#0284c7,color:#111827
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Client / User | Sends incoming emails |
| FastAPI | Receives and validates email requests |
| Main Orchestrator | Coordinates specialized agents |
| Email Classification Agent | Classifies emails and determines priority |
| Meeting Scheduling Agent | Extracts meeting date, time, and duration |
| Bug Feedback Agent | Detects bugs and identifies severity |
| GitHub Integration | Creates GitHub issues (planned) |
| Google Calendar Integration | Checks availability and schedules meetings (planned) |
| Result Processing | Combines and returns agent results |
| Web Dashboard | Displays processing information (planned) |

### Data Processing Flow

1. The client submits an email to the FastAPI backend.
2. FastAPI validates the incoming email.
3. The Main Orchestrator receives the email.
4. The Email Classification Agent identifies its category and priority.
5. The Orchestrator invokes the appropriate specialized agent.
6. The Meeting Agent extracts meeting information, or the Bug Agent analyzes technical feedback.
7. The Orchestrator combines the results.
8. FastAPI returns the structured processing response.
9. Future integrations will connect GitHub, Google Calendar, and the Web Dashboard.

**Note:** Email classification, meeting extraction, bug detection, and orchestrator integration are currently implemented. GitHub API integration, Google Calendar integration, persistent database storage, and the Web Dashboard are planned features.## 🔄 4. How SmartMail Works

The following workflow explains how an incoming email is processed.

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

### Processing stages

1. Receive an email.
2. Classify its category and priority.
3. Identify the appropriate processing agent.
4. Extract relevant information.
5. Combine agent results through the orchestrator.
6. Return structured processing results.

---

## 🤖 5. Multi-Agent System

### 5.1 Email Classification Agent

Responsible for analyzing incoming emails and determining their category and priority.

**Supported categories:**

- Technical Issue
- Meeting Request
- Billing
- Sales
- Support
- General

**Priority levels:**

| Priority | Description |
|---|---|
| Critical | Production outages and serious incidents |
| High | Urgent requests and important deadlines |
| Medium | Regular business communication |
| Low | Newsletters and promotional messages |

**Capabilities:**

- Email categorization
- Priority identification
- Action requirement detection
- Suggested action generation
- Classification explanation

### 5.2 Meeting Scheduling Agent

Responsible for detecting meeting requests and extracting scheduling information.

**Capabilities:**

- Meeting request detection
- Meeting date extraction
- Meeting time extraction
- Duration extraction
- Meeting title identification
- Scheduling information validation

**Example output:**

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

Google Calendar availability checking and automatic event creation are planned.

### 5.3 Bug Feedback Agent

Responsible for detecting software bugs and technical feedback from incoming emails.

**Capabilities:**

- Bug report detection
- Bug title extraction
- Bug description extraction
- Severity identification
- Affected component identification
- GitHub issue preparation

**Severity levels:**

- Critical
- High
- Medium
- Low

**Example output:**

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

Automatic GitHub issue creation is planned.

### 5.4 GitHub Integration Agent (Planned)

The GitHub Agent will connect detected bug reports to GitHub repositories.

**Planned capabilities:**

- GitHub API integration
- Automatic issue creation
- Issue title and description generation
- Severity-based labels
- Repository-specific issue management
- Created issue URL tracking

### 5.5 Main Orchestrator

The orchestrator coordinates all specialized agents.

**Responsibilities:**

- Process incoming emails.
- Invoke the Email Classification Agent.
- Invoke the Meeting Scheduling Agent when appropriate.
- Invoke the Bug Feedback Agent.
- Combine agent outputs.
- Handle processing errors.
- Return structured results.

---

## 🧰 6. Technology Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,fastapi,git,github,vscode" alt="SmartMail technology stack" />
</p>

| Technology | Purpose |
|---|---|
| Python | Core application development |
| FastAPI | Backend API framework |
| Pydantic | Data validation and structured models |
| Regular Expressions | Information extraction |
| Git | Version control |
| GitHub | Source code and planned issue integration |
| Gmail API | Planned email integration |
| Google Calendar API | Planned meeting integration |
| OpenAI API | Planned advanced AI-powered processing |
| Web Technologies | Planned dashboard development |

---

## 📁 7. Project Structure

```text
SmartMail-AI-Agent/
│
├── app/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── email_agent.py
│   │   ├── meeting_agent.py
│   │   ├── bug_agent.py
│   │   ├── github_agent.py
│   │   └── orchestrator.py
│   │
│   ├── models/
│   │   └── email_models.py
│   │
│   ├── integrations/
│   │
│   ├── data/
│   │   └── sample_emails.py
│   │
│   └── main.py
│
├── test_bug.py
├── test_meeting.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

*Note: `github_agent.py` and some integration files are planned additions. The actual project structure will be updated as development progresses.*

---

## ⚙️ 8. Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Visual Studio Code
- GitHub account

### Step 1: Clone the repository

```bash
git clone https://github.com/Dhanush782006/SmartMail-AI-Agent.git
```

### Step 2: Navigate to the project

```bash
cd SmartMail-AI-Agent
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure environment variables

Create a `.env` file in the project root when external integrations are configured.

Example:

```env
OPENAI_API_KEY=your_openai_api_key
GITHUB_TOKEN=your_github_token
GITHUB_REPOSITORY=Dhanush782006/SmartMail-AI-Agent
```

Never commit `.env` or expose API keys and access tokens.

### Step 7: Run the application

```bash
python -m uvicorn app.main:app --reload
```

Local API:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 🧪 9. Testing and Current Results

SmartMail currently supports local testing of email classification, meeting extraction, and bug detection.

Run meeting agent test:

```bash
python test_meeting.py
```

Run bug feedback agent test:

```bash
python test_bug.py
```

The integrated application has successfully processed the current five-email sample dataset.

| Metric | Result |
|---|---:|
| Total Emails | 5 |
| Successful | 5 |
| Failed | 0 |
| Meeting Requests Detected | 1 |
| Critical Bug Reports Detected | 1 |

These results are from sample testing and are not production performance benchmarks.

---

## 🔐 10. Security

Security is an important part of SmartMail development.

- Store credentials in environment variables.
- Exclude `.env` from Git commits.
- Never expose GitHub access tokens.
- Use minimum required API permissions.
- Validate incoming email data.
- Handle API errors safely.
- Avoid exposing sensitive email content in logs.

---

## 🗺️ 11. Development Roadmap

| Phase | Development | Status |
|---|---|---|
| 1 | Project setup and backend API | Completed |
| 2 | Email Classification Agent | Completed |
| 3 | Meeting Scheduling Agent | Completed |
| 4 | Bug Feedback Agent | Completed |
| 5 | Multi-Agent Orchestrator Integration | Completed |
| 6 | GitHub API Integration | Planned |
| 7 | Gmail Integration | Planned |
| 8 | Google Calendar Integration | Planned |
| 9 | Web Dashboard | Planned |
| 10 | OpenAI API Integration | Planned |
| 11 | End-to-End Testing and Deployment | Planned |

---

## 🔮 12. Future Enhancements

- Advanced AI-based email understanding
- Automatic email response drafting
- Gmail inbox synchronization
- Smart meeting scheduling
- Calendar conflict detection
- Automatic GitHub issue creation
- Client feedback analysis
- Email analytics and reporting
- Real-time notifications
- Multi-user support
- Modern interactive web dashboard
---
<p align="center">
  <strong>SmartMail AI Agent</strong>
  <br/>
  Making Email Management Intelligent, Automated, and Productive. 🚀
</p>
