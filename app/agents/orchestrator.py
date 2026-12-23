
from app.agents.email_agent import classify_email
from app.agents.meeting_agent import process_meeting_email
from app.agents.bug_agent import process_bug_email


def process_emails(emails):

    processed_emails = []

    for email in emails:

        try:

            # Step 1: Classify email
            classification = classify_email(email)

            # Step 2: Meeting Agent
            meeting_details = None

            if classification["category"] == "meeting_request":
                meeting_details = process_meeting_email(email)

            # Step 3: Bug Feedback Agent
            bug_details = process_bug_email(email)

            # Step 4: Prepare final result
            result = {
                **email,
                "classification": classification,
                "meeting_details": meeting_details,
                "bug_details": bug_details,
                "status": "processed"
            }

        except Exception as error:

            result = {
                **email,
                "classification": None,
                "meeting_details": None,
                "bug_details": None,
                "status": "failed",
                "error": str(error)
            }

        processed_emails.append(result)

    return processed_emails
