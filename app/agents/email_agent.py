
import re

from app.models.email_models import EmailClassification


# SmartMail Local Email Classification Agent
# Works without OpenAI API or internet access.


def contains_keyword(text, keywords):
    """Check whether any keyword or phrase exists in text."""
    return any(keyword in text for keyword in keywords)


def classify_email(email):

    # Get email information safely
    sender = email.get("sender", "")
    subject = email.get("subject", "")
    body = email.get("body", "")

    # Combine email content
    text = f"{sender} {subject} {body}".lower()

    # ---------------------------------
    # STEP 1: Identify Email Category
    # ---------------------------------

    if contains_keyword(text, [
      
"server is down",
"production server",
"production application",
"system outage",
"application crash",
"customers cannot access",
"bug",
"error",
        "not working", "technical issue", "crash",
        "failed", "exception", "security breach"
    ]):
        category = "technical_issue"

    elif contains_keyword(text, [
        "meeting", "schedule a call", "book a call",
        "calendar", "appointment", "zoom call",
        "teams meeting", "discuss this"
    ]):
        category = "meeting_request"

    elif contains_keyword(text, [
        "invoice", "payment", "billing",
        "refund", "subscription", "price charged"
    ]):
        category = "billing"

    elif contains_keyword(text, [
        "sales", "purchase", "buy",
        "quotation", "proposal", "pricing"
    ]):
        category = "sales"

    elif contains_keyword(text, [
        "help", "complaint", "customer support",
        "assistance", "issue with my account"
    ]):
        category = "support"

    else:
        category = "general"

    # ---------------------------------
    # STEP 2: Identify Email Priority
    # ---------------------------------

    critical_keywords = [
        "production server is down",
        "server down",
        "system outage",
        "security breach",
        "data breach",
        "critical failure",
        "all customers affected",
        "service unavailable"
    ]

    high_keywords = [
        "urgent",
        "immediately",
        "asap",
        "emergency",
        "deadline",
        "before friday",
        "blocking",
        "important client",
        "overdue"
    ]

    low_keywords = [
        "newsletter",
        "unsubscribe",
        "promotional offer",
        "advertisement",
        "weekly update",
        "no action required"
    ]

    if contains_keyword(text, critical_keywords):
        priority = "critical"

    elif contains_keyword(text, high_keywords):
        priority = "high"

    elif contains_keyword(text, low_keywords):
        priority = "low"

    else:
        priority = "medium"

    # ---------------------------------
    # STEP 3: Determine Required Action
    # ---------------------------------

    requires_action = priority in ["critical", "high"] or (
        category in [
            "meeting_request",
            "technical_issue",
            "support",
            "billing"
        ]
        and priority == "medium"
    )

    # ---------------------------------
    # STEP 4: Generate Suggested Action
    # ---------------------------------

    if category == "technical_issue":
        suggested_action = (
            "Investigate the technical issue and "
            "assign it to the development team."
        )

    elif category == "meeting_request":
        suggested_action = (
            "Extract the proposed meeting date and time "
            "and check calendar availability."
        )

    elif category == "billing":
        suggested_action = (
            "Forward the billing request to the finance team."
        )

    elif category == "sales":
        suggested_action = (
            "Forward the sales enquiry to the sales team."
        )

    elif category == "support":
        suggested_action = (
            "Review the customer issue and prepare a response."
        )

    else:
        suggested_action = (
            "Review the email and respond if necessary."
        )

    # ---------------------------------
    # STEP 5: Explain Classification
    # ---------------------------------

    reason = (
        f"Email classified as {priority.upper()} priority "
        f"under the {category} category."
    )

    # ---------------------------------
    # STEP 6: Return Pydantic Result
    # ---------------------------------

    result = EmailClassification(
        priority=priority,
        category=category,
        reason=reason,
        requires_action=requires_action,
        suggested_action=suggested_action
    )

    return result.model_dump()
