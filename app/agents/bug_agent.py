
import re


# SmartMail Bug Feedback Agent
# Works locally without OpenAI API.

BUG_KEYWORDS = [
    "bug",
    "defect",
    "not working",
    "does not work",
    "doesn't work",
    "crash",
    "application error",
    "unexpected behavior",
    "unexpected behaviour",
    "broken",
    "exception",
    "fails",
    "failure",
    "issue with the application",
    "server down",
    "server is down",
    "production down",
    "production application is completely down",
    "system outage",
    "service unavailable",
    "customers cannot access",
    "cannot access the platform",
    "unable to access",
    "application is down"
]





CRITICAL_KEYWORDS = [
    "production down",
    "production server is down",
    "production application is completely down",
    "system outage",
    "security breach",
    "data loss",
    "all users affected",
    "customers cannot access",
    "customers cannot access the platform",
    "cannot access the application",
    "service unavailable",
    "application is down"
]



HIGH_KEYWORDS = [
    "login failure",
    "payment failure",
    "blocks users",
    "blocking",
    "unable to login",
    "unable to log in",
    "important functionality"
]


LOW_KEYWORDS = [
    "minor",
    "cosmetic",
    "slightly",
    "small issue",
    "visual issue"
]


def contains_keyword(text, keywords):
    return any(keyword in text for keyword in keywords)


def is_bug_report(email):

    subject = email.get("subject", "")
    body = email.get("body", "")

    text = f"{subject} {body}".lower()

    return contains_keyword(text, BUG_KEYWORDS)


def extract_severity(text):

    text = text.lower()

    if contains_keyword(text, CRITICAL_KEYWORDS):
        return "critical"

    elif contains_keyword(text, HIGH_KEYWORDS):
        return "high"

    elif contains_keyword(text, LOW_KEYWORDS):
        return "low"

    return "medium"



def extract_component(text):

    text = text.lower()

    components = {
        "Server / Infrastructure": [
            "server",
            "production down",
            "system outage",
            "service unavailable",
            "infrastructure"
        ],

        "Login": [
            "login",
            "sign in",
            "authentication"
        ],

        "Payment": [
            "payment",
            "checkout",
            "billing"
        ],

        "Dashboard": [
            "dashboard"
        ],

        "Database": [
            "database",
            "data storage"
        ],

        "API": [
            "api",
            "endpoint"
        ],

        "UI": [
            "button",
            "page",
            "screen",
            "interface"
        ]
    }

    for component, keywords in components.items():

        if contains_keyword(text, keywords):
            return component

    return "Unknown"



def extract_bug_details(email):

    sender = email.get("sender", "")
    subject = email.get("subject", "")
    body = email.get("body", "")

    text = f"{subject} {body}".lower()

    bug_detected = is_bug_report(email)

    if not bug_detected:

        return {
            "bug_detected": False,
            "status": "not_a_bug_report"
        }

    severity = extract_severity(text)

    component = extract_component(text)

    description = body.strip()

    return {
        "sender": sender,
        "bug_detected": True,
        "bug_title": subject.strip(),
        "bug_description": description,
        "severity": severity,
        "affected_component": component,
        "github_issue_ready": True,
        "github_issue_status": "pending_creation",
        "status": "bug_detected"
    }


def process_bug_email(email):

    return extract_bug_details(email)
