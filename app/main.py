from fastapi import FastAPI
from app.data.sample_emails import SAMPLE_EMAILS
from app.agents.orchestrator import process_emails
app = FastAPI(
    title="SmartMail AI Agent",
    description="Intelligent Email Management System",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Welcome to SmartMail AI Agent!",
        "status": "Running successfully",
        "project": "SmartMail AI"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }
@app.get("/api/sample-emails")
def get_sample_emails():

    return {
        "total": len(SAMPLE_EMAILS),
        "emails": SAMPLE_EMAILS
    }

@app.post("/api/emails/classify")
def classify_sample_emails():

    results = process_emails(SAMPLE_EMAILS)

    successful = sum(
        1 for email in results
        if email["status"] == "processed"
    )

    return {
        "total": len(results),
        "successful": successful,
        "failed": len(results) - successful,
        "results": results
    }
