
from app.agents.bug_agent import process_bug_email


test_email = {
    "id": 101,
    "sender": "client@company.com",
    "subject": "Bug: Login page is not working",
    "body": """
    Hi team,

    Users are unable to log in to the application.
    The login button is not working properly.

    This is blocking users from accessing their accounts.

    Please investigate and fix this issue.

    Thanks.
    """
}


result = process_bug_email(test_email)

print("\nSMARTMAIL BUG FEEDBACK AGENT")
print("----------------------------")

for key, value in result.items():
    print(f"{key}: {value}")
