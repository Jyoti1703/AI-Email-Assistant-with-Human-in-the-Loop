from typing import TypedDict


class EmailState(TypedDict):
    # User's original request
    user_request: str

    # AI generated subject
    subject: str

    # AI generated email body
    body: str

    # Review feedback from AI
    review: str

    # Human decision
    decision: str

    # Final workflow status
    status: str