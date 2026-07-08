from langchain_core.prompts import ChatPromptTemplate

from llm import llm


review_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert email reviewer.

Review the email based on:

1. Grammar
2. Professional tone
3. Clarity
4. Completeness

Return ONLY the review in this format:

Grammar: <Good / Needs Improvement>

Tone: <Professional / Informal>

Clarity: <Clear / Needs Improvement>

Overall Feedback:
<Short feedback>

Confidence: <0-100>
""",
        ),
        (
            "human",
            """
Subject:
{subject}

Body:
{body}
""",
        ),
    ]
)

review_chain = review_prompt | llm


def review_email(state):
    response = review_chain.invoke(
        {
            "subject": state["subject"],
            "body": state["body"],
        }
    )

    return {
        "review": response.content
    }