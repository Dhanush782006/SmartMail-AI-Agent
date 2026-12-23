
from pydantic import BaseModel
from typing import Literal


class EmailClassification(BaseModel):

    priority: Literal[
        "critical",
        "high",
        "medium",
        "low"
    ]

    category: Literal[
        "technical_issue",
        "meeting_request",
        "billing",
        "sales",
        "support",
        "general"
    ]

    reason: str

    requires_action: bool

    suggested_action: str
