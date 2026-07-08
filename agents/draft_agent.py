from langchain_core.prompts import ChatPromptTemplate

from llm import llm


draft_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a professional email writing assistant.

            Generate a professional email based on the user's request.

            Return the email in the following format:

            Subject: <subject>

            Body:
            <body>
            """,
                    ),
                    ("human", "{request}"),
    ]
)


draft_chain = draft_prompt | llm


def draft_email(state):
    response = draft_chain.invoke(
        {
            "request": state["user_request"]
        }
    )

    content = response.content

    subject = ""
    body = ""

    if "Body:" in content:
        subject_part, body_part = content.split("Body:", 1)
        subject = subject_part.replace("Subject:", "").strip()
        body = body_part.strip()

    return {
        "subject": subject,
        "body": body,
    }