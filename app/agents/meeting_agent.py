
import re
from datetime import datetime, date, timedelta


# ==========================================
# SMARTMAIL MEETING SCHEDULING AGENT
# ==========================================

MEETING_KEYWORDS = [
    "meeting",
    "schedule a call",
    "book a call",
    "appointment",
    "project discussion",
    "zoom call",
    "teams meeting",
    "conference call",
    "let's discuss",
    "calendar invite"
]


def is_meeting_request(text):
    """Check whether an email contains a meeting request."""

    text = text.lower()

    return any(
        keyword in text
        for keyword in MEETING_KEYWORDS
    )


def extract_meeting_date(text):
    """Extract an explicitly mentioned meeting date."""

    text = text.lower()

    # Format: 2026-12-26
    iso_match = re.search(
        r"\b(\d{4})-(\d{1,2})-(\d{1,2})\b",
        text
    )

    if iso_match:
        try:
            year, month, day = map(int, iso_match.groups())
            return date(year, month, day).isoformat()
        except ValueError:
            return None

    # Format: December 26, 2026 / 26 December 2026
    month_pattern = (
        r"(january|february|march|april|may|june|"
        r"july|august|september|october|november|december)"
    )

    patterns = [
        rf"\b{month_pattern}\s+(\d{{1,2}})(?:st|nd|rd|th)?"
        rf"(?:,\s*|\s+)(\d{{4}})\b",

        rf"\b(\d{{1,2}})(?:st|nd|rd|th)?\s+"
        rf"{month_pattern}\s+(\d{{4}})\b"
    ]

    for index, pattern in enumerate(patterns):

        match = re.search(pattern, text)

        if match:
            try:
                if index == 0:
                    month_name, day, year = match.groups()
                else:
                    day, month_name, year = match.groups()

                parsed = datetime.strptime(
                    f"{month_name} {day} {year}",
                    "%B %d %Y"
                )

                return parsed.date().isoformat()

            except ValueError:
                return None

    # Format: 26/12/2026 or 26-12-2026
    numeric_match = re.search(
        r"\b(\d{1,2})[/-](\d{1,2})[/-](\d{4})\b",
        text
    )

    if numeric_match:
        day, month, year = map(
            int,
            numeric_match.groups()
        )

        try:
            return date(year, month, day).isoformat()
        except ValueError:
            return None

    # Relative dates
    today = date.today()

    if re.search(r"\btomorrow\b", text):
        return (today + timedelta(days=1)).isoformat()

    if re.search(r"\btoday\b", text):
        return today.isoformat()

    return None


def extract_meeting_time(text):
    """Extract meeting time from email."""

    pattern = (
        r"\b("
        r"(?:1[0-2]|0?[1-9])"
        r"(?::[0-5]\d)?\s*(?:am|pm)"
        r"|"
        r"(?:[01]?\d|2[0-3]):[0-5]\d"
        r")\b"
    )

    match = re.search(pattern, text.lower())

    if match:
        return match.group(1).replace(" ", "").upper()

    return None


def extract_duration(text):
    """Extract meeting duration."""

    pattern = (
        r"\b(\d+)\s*"
        r"(minutes?|mins?|hours?|hrs?)\b"
    )

    match = re.search(pattern, text.lower())

    if not match:
        return None

    amount = int(match.group(1))
    unit = match.group(2)

    if unit.startswith(("hour", "hr")):
        return amount * 60

    return amount


def extract_meeting_details(email):
    """
    Main function:
    Extract meeting details from an email.
    """

    sender = email.get("sender", "")
    subject = email.get("subject", "")
    body = email.get("body", "")

    text = f"{subject} {body}"

    # Check meeting request
    meeting_found = is_meeting_request(text)

    if not meeting_found:

        return {
            "sender": sender,
            "subject": subject,
            "is_meeting_request": False,
            "requires_scheduling": False,
            "meeting_date": None,
            "meeting_time": None,
            "duration_minutes": None,
            "meeting_title": None,
            "status": "not_a_meeting_request"
        }

    # Extract information
    meeting_date = extract_meeting_date(text)

    meeting_time = extract_meeting_time(text)

    duration = extract_duration(text)

    # Determine if more information is needed
    if meeting_date and meeting_time:

        status = "ready_for_availability_check"

    else:

        status = "needs_more_information"

    requires_scheduling = bool(
        meeting_date and meeting_time
    )

    return {
        "sender": sender,
        "subject": subject,
        "is_meeting_request": True,
        "requires_scheduling": requires_scheduling,
        "meeting_date": meeting_date,
        "meeting_time": meeting_time,
        "duration_minutes": duration,
        "meeting_title": subject,
        "status": status
    }


# Function used by other SmartMail agents
def process_meeting_email(email):

    return extract_meeting_details(email)
