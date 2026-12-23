
from app.agents.meeting_agent import process_meeting_email

email = {
    "sender": "manager@company.com",
    "subject": "Project Discussion Meeting",
    "body": """
    Hi team,

    Can we schedule a project discussion
    on December 26, 2026, at 3:00 PM?

    The meeting duration will be 30 minutes.

    Please confirm your availability.

    Thanks.
    """
}

result = process_meeting_email(email)

print("\nSMARTMAIL MEETING AGENT RESULT")
print("--------------------------------")

for key, value in result.items():
    print(f"{key}: {value}")
